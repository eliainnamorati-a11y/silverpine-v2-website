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
        'facts': [
            ('Position', 'Founder & President, Silverpine AG'),
            ('Education', 'lic. rer. pol. (Economics), University of Basel'),
            ('Board Roles', 'Institut Straumann AG · Chairman, Grand Hotel Les Trois Rois'),
            ('Base', 'Ennetbürgen & Geneva, Switzerland'),
        ],
        'quote': '“Our capital is patient, our perspective generational, and our mandate uncompromising: to build sustainable value that compounds over decades.”',
        'quote_attr': 'Stefan Meister — Founder & President',
        'bio': [
            'Stefan Meister brings several decades of international leadership, governance, and investment experience. After completing his studies in Economics (lic. rer. pol.) in Basel, Switzerland, he began his career in finance and controlling at Sandoz Pharma AG (today Novartis).',
            'He later joined Celesio AG (today PHOENIX Pharma SE), where he initially served as CFO of the UK operations and played a key role in the acquisition and integration of the UK pharmaceutical wholesale and pharmacy business. In 1999, he was appointed to the Management Board of the group in Stuttgart, holding responsibility for finance and key central functions, including the rapidly expanding international pharmacy business.',
            'Subsequently, he joined the Management Board of Franz Haniel & Cie. GmbH in Germany as CFO, overseeing multiple business units and group-wide functions.',
            'From 2011 to 2024, Stefan Meister served as Chief Operating Officer of Waypoint Capital (today B-FLEXION) in Geneva. In this role, he was also Managing Director, Board Member, and Vice Chairman across the group and its portfolio companies, managing a globally diversified multi-asset investment portfolio.',
            'He currently serves on the Board of Directors of Institut Straumann AG and is Chairman of the Board of Grand Hotel Les Trois Rois in Basel. He is also engaged in various initiatives at the University of St. Gallen.',
        ],
        'highlights_label': 'Leadership & Governance',
        'highlights': [
            ('2019 – Present', 'Founder & President, Silverpine AG'),
            ('2011 – 2024', 'Chief Operating Officer & Vice Chairman, Waypoint Capital (B-FLEXION), Geneva'),
            ('Management Board', 'Chief Financial Officer, Franz Haniel & Cie. GmbH, Germany'),
            ('Management Board', 'Group Finance & International Operations, Celesio AG (PHOENIX Pharma SE)'),
            ('Board Mandates', 'Board of Directors, Institut Straumann AG · Chairman, Grand Hotel Les Trois Rois'),
        ],
    },
    {
        'slug': 'daniel-meister.html',
        'name': 'Daniel Meister',
        'role': 'Managing Partner',
        'photo': 'assets/images/Daniel-Meister-hs.webp',
        'meta_desc': 'Daniel Meister — Managing Partner & Head of Real Estate at Silverpine AG. International entrepreneurship and Swiss wealth management expertise.',
        'facts': [
            ('Position', 'Managing Partner · Head of Real Estate'),
            ('Education', 'MSc Wealth Management (Université de Genève / SFI) · BSc Entrepreneurship (Babson College)'),
            ('Oversight', 'Silverpine Real Estate Division & Fortis Capital (Luxembourg)'),
            ('Languages', 'German, English, French, Spanish, Italian'),
        ],
        'quote': '“What unites us is simple: we care about what we build, and who we build it for.”',
        'quote_attr': 'Daniel Meister — Managing Partner',
        'bio': [
            'Daniel Meister holds a Bachelor’s degree in Entrepreneurship from Babson College, Massachusetts (2019), during which he was also a visiting student at Università Bocconi, and a Master’s degree in Wealth Management from the Université de Genève (2022), completed within the Swiss Finance Institute program (SFI).',
            'He began his career at Silverpine AG in 2019, where he has been actively involved in the firm’s asset management activities, including Fortis Capital in Luxembourg, which he oversees. In 2022, he completed a professional internship at Comgest Asset Management in Paris, focusing on U.S. equities.',
            'Since 2023, Daniel heads the Real Estate division at Silverpine AG. With an international academic and professional background, he combines an entrepreneurial mindset with solid investment expertise.',
            'He is fluent in German, English, French, Spanish, and Italian, enabling him to work effectively with a diverse, international client base.',
        ],
        'highlights_label': 'Experience & Education',
        'highlights': [
            ('2023 – Present', 'Head of Real Estate Division & Managing Partner, Silverpine AG'),
            ('2019 – Present', 'Asset Management & Oversight of Fortis Capital (Luxembourg), Silverpine AG'),
            ('2022', 'U.S. Equities Internship, Comgest Asset Management, Paris'),
            ('2022', 'Master’s in Wealth Management, Université de Genève (Swiss Finance Institute)'),
            ('2019', 'Bachelor’s in Entrepreneurship, Babson College · Visiting Student, Università Bocconi'),
        ],
    },
    {
        'slug': 'marco-meister.html',
        'name': 'Marco Meister',
        'role': 'Managing Partner',
        'photo': 'assets/images/Marco-Meister.webp',
        'meta_desc': 'Marco Meister — Managing Partner at Silverpine AG. Technology entrepreneur, inventor, and University of St. Gallen economics graduate.',
        'facts': [
            ('Position', 'Managing Partner, Silverpine AG'),
            ('Education', 'BA Economics, University of St. Gallen (HSG)'),
            ('Entrepreneurship', 'Founder, atwork Corporate AG (2018)'),
            ('Languages', 'German, English, Spanish'),
        ],
        'quote': None,
        'quote_attr': None,
        'bio': [
            'Marco Meister holds a Bachelor’s degree in Economics from the University of St. Gallen (2018). During his studies, he was a visiting student at Brown University, Columbia University, the Wharton School of the University of Pennsylvania, as well as at the National University of Singapore.',
            'He is an accomplished technology entrepreneur and inventor, having founded atwork Corporate AG in 2018, a leading provider of advanced people analytics solutions.',
            'Since 2026, Marco Meister has been active at Silverpine in asset management. He combines a strong entrepreneurial mindset with international academic exposure and a technology-driven perspective on investment processes.',
            'He is fluent in German, English, and Spanish.',
        ],
        'highlights_label': 'Experience & Education',
        'highlights': [
            ('2026 – Present', 'Managing Partner, Asset Management, Silverpine AG'),
            ('2018 – Present', 'Founder, atwork Corporate AG — Advanced People Analytics'),
            ('2018', 'Bachelor’s in Economics, University of St. Gallen (HSG)'),
            ('Global Studies', 'Visiting Student — Wharton (UPenn), Columbia University, Brown University & NUS Singapore'),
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

    /* Unified Image 3 Editorial Button (LABEL   ↗ / LINE) */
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

    /* Top Breadcrumb Bar (sits cleanly beneath header) */
    .sp-profile-top-bar {{
      padding-top: 108px;
      background-color: var(--sp-white);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-profile-crumb-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
      padding: 18px 0;
      border-left: 1px solid var(--sp-hairline);
      border-right: 1px solid var(--sp-hairline);
      padding-left: clamp(24px, 3.2vw, 44px);
      padding-right: clamp(24px, 3.2vw, 44px);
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

    /* Main Split Profile Section — Unbroken Edge-to-Edge Vertical Hairlines */
    .sp-profile-main {{
      background-color: var(--sp-white);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-profile-grid {{
      display: grid;
      grid-template-columns: 0.88fr 1.12fr;
      border-left: 1px solid var(--sp-hairline);
      border-right: 1px solid var(--sp-hairline);
    }}

    /* Left Column: Sticky Portrait & Quick Facts */
    .sp-profile-left {{
      border-right: 1px solid var(--sp-hairline);
      padding: clamp(44px, 6vh, 72px) clamp(24px, 3.2vw, 44px) clamp(64px, 8vh, 96px);
    }}

    .sp-profile-sticky {{
      position: sticky;
      top: 96px;
    }}

    .sp-profile-portrait {{
      width: 100%;
      aspect-ratio: 3 / 3.7;
      overflow: hidden;
      background-color: var(--sp-grey);
      margin-bottom: 32px;
    }}

    .sp-profile-portrait img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center top;
    }}

    .sp-facts-list {{
      border-top: 1px solid var(--sp-hairline);
    }}

    .sp-fact-row {{
      padding: 15px 0;
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-fact-label {{
      display: block;
      font-size: 9.5px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--sp-subtle);
      margin-bottom: 5px;
    }}

    .sp-fact-val {{
      font-size: 13px;
      line-height: 1.55;
      color: var(--sp-ink);
      font-weight: 400;
    }}

    /* Right Column: Name, Editorial Quote, Full Bio, Milestones */
    .sp-profile-right {{
      padding: clamp(44px, 6vh, 72px) clamp(28px, 4vw, 60px) clamp(64px, 8vh, 96px);
      display: flex;
      flex-direction: column;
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

    /* Editorial Quote Band (Zero italics, zero orange marks, crisp light grey #f8f8f8) */
    .sp-profile-quote {{
      background-color: var(--sp-grey);
      border-left: 2px solid var(--sp-ink);
      padding: clamp(24px, 3vw, 36px) clamp(24px, 3.2vw, 40px);
      margin: 0 0 40px 0;
    }}

    .sp-profile-quote blockquote {{
      font-family: var(--font-display);
      font-size: clamp(21px, 2vw, 28px);
      font-weight: 300;
      font-style: normal;
      line-height: 1.38;
      color: var(--sp-ink);
      margin: 0 0 14px 0;
    }}

    .sp-profile-quote cite {{
      display: block;
      font-style: normal;
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--sp-subtle);
    }}

    .sp-bio-paragraphs {{
      display: flex;
      flex-direction: column;
      gap: 20px;
      margin-bottom: 48px;
    }}

    .sp-bio-paragraphs p {{
      font-size: 14.5px;
      line-height: 1.88;
      color: var(--sp-muted);
      margin: 0;
      max-width: 640px;
    }}

    /* Career & Academic Milestones */
    .sp-milestones {{
      border-top: 1px solid var(--sp-hairline);
      padding-top: 34px;
      margin-bottom: 44px;
    }}

    .sp-milestones-list {{
      margin-top: 20px;
      border-top: 1px solid var(--sp-hairline);
    }}

    .sp-milestone-item {{
      display: grid;
      grid-template-columns: 145px 1fr;
      gap: 20px;
      padding: 15px 0;
      border-bottom: 1px solid var(--sp-hairline);
      align-items: baseline;
    }}

    .sp-milestone-period {{
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--sp-subtle);
    }}

    .sp-milestone-text {{
      font-size: 13.5px;
      line-height: 1.6;
      color: var(--sp-ink);
      font-weight: 400;
    }}

    .sp-profile-actions {{
      display: flex;
      align-items: center;
      gap: 36px;
      flex-wrap: wrap;
    }}

    /* Other Team Members Band — Continuous Vertical Hairline Grid on #f8f8f8 */
    .sp-other-team {{
      background-color: var(--sp-grey);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-other-team-head {{
      border-left: 1px solid var(--sp-hairline);
      border-right: 1px solid var(--sp-hairline);
      border-bottom: 1px solid var(--sp-hairline);
      padding: clamp(44px, 5.5vh, 64px) clamp(24px, 3.2vw, 44px) 28px;
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 20px;
      flex-wrap: wrap;
    }}

    .sp-other-team-title {{
      font-family: var(--font-display);
      font-size: clamp(28px, 3vw, 42px);
      font-weight: 300;
      line-height: 1.08;
      color: var(--sp-ink);
      margin: 10px 0 0 0;
    }}

    .sp-other-team-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      border-left: 1px solid var(--sp-hairline);
      border-right: 1px solid var(--sp-hairline);
    }}

    .sp-other-card {{
      padding: clamp(32px, 4vw, 48px) clamp(24px, 3.2vw, 44px) clamp(52px, 6.5vh, 76px);
      display: grid;
      grid-template-columns: 150px 1fr;
      gap: 28px;
      align-items: center;
      transition: background-color 0.35s ease;
    }}
    .sp-other-card:first-child {{
      border-right: 1px solid var(--sp-hairline);
    }}
    .sp-other-card:hover {{
      background-color: rgba(255, 255, 255, 0.55);
    }}

    .sp-other-thumb {{
      display: block;
      width: 100%;
      aspect-ratio: 3 / 3.8;
      overflow: hidden;
      background-color: #e8e8e8;
    }}
    .sp-other-thumb img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center top;
      transition: transform 0.75s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}
    .sp-other-card:hover .sp-other-thumb img {{
      transform: scale(1.04);
    }}

    .sp-other-name {{
      font-family: var(--font-display);
      font-size: clamp(22px, 2vw, 28px);
      font-weight: 300;
      color: var(--sp-ink);
      margin: 0 0 6px 0;
    }}

    .sp-other-role {{
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--sp-subtle);
      margin: 0 0 22px 0;
    }}

    @media (max-width: 980px) {{
      .sp-profile-grid,
      .sp-other-team-grid {{
        grid-template-columns: 1fr;
      }}
      .sp-profile-left {{
        border-right: none;
        border-bottom: 1px solid var(--sp-hairline);
      }}
      .sp-profile-sticky {{
        position: static;
      }}
      .sp-other-card:first-child {{
        border-right: none;
        border-bottom: 1px solid var(--sp-hairline);
      }}
    }}

    @media (max-width: 600px) {{
      .sp-milestone-item {{
        grid-template-columns: 1fr;
        gap: 4px;
      }}
      .sp-other-card {{
        grid-template-columns: 100px 1fr;
        gap: 18px;
      }}
    }}

    {SPRINGS_HEADER_CSS}
    {shared_menu_footer_css}
"""

for person in TEAM_PROFILES:
    facts_html = "".join([
        f'<div class="sp-fact-row"><span class="sp-fact-label">{lbl}</span><div class="sp-fact-val">{val}</div></div>'
        for lbl, val in person['facts']
    ])

    quote_html = ""
    if person['quote']:
        quote_html = f"""
            <div class="sp-profile-quote">
              <blockquote>{person['quote']}</blockquote>
              <cite>{person['quote_attr']}</cite>
            </div>
"""

    bio_html = "".join([f'<p>{para}</p>' for para in person['bio']])

    milestones_html = "".join([
        f'<div class="sp-milestone-item"><span class="sp-milestone-period">{period}</span><div class="sp-milestone-text">{desc}</div></div>'
        for period, desc in person['highlights']
    ])

    others = [p for p in TEAM_PROFILES if p['slug'] != person['slug']]
    others_html = "".join([
        f'''<article class="sp-other-card">
            <a href="{o['slug']}" class="sp-other-thumb">
              <img src="{o['photo']}" alt="{o['name']} — {o['role']}" loading="lazy" />
            </a>
            <div>
              <h3 class="sp-other-name">{o['name']}</h3>
              <p class="sp-other-role">{o['role']}</p>
              <a href="{o['slug']}" class="sp-proj-btn">
                <span>View Profile</span>
                <span class="arr">&#8599;</span>
              </a>
            </div>
          </article>'''
        for o in others
    ])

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
    <!-- Top Breadcrumb Navigation -->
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

    <!-- Main Architectural Profile Split -->
    <section class="sp-profile-main">
      <div class="sp-container">
        <div class="sp-profile-grid">
          <!-- Left: Sticky Portrait & Quick Facts -->
          <div class="sp-profile-left">
            <div class="sp-profile-sticky">
              <div class="sp-profile-portrait">
                <img src="{person['photo']}" alt="{person['name']} — {person['role']}" fetchpriority="high" />
              </div>
              <div class="sp-facts-list">
                {facts_html}
              </div>
            </div>
          </div>

          <!-- Right: Heading, Editorial Quote, Biography, Milestones -->
          <div class="sp-profile-right">
            <span class="sp-eyebrow">{person['role']}</span>
            <h1 class="sp-profile-name">{person['name']}</h1>
            {quote_html}
            <div class="sp-bio-paragraphs">
              {bio_html}
            </div>

            <div class="sp-milestones">
              <span class="sp-eyebrow">{person['highlights_label']}</span>
              <div class="sp-milestones-list">
                {milestones_html}
              </div>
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

    <!-- Cross-Navigation to Other Team Members -->
    <section class="sp-other-team">
      <div class="sp-container">
        <div class="sp-other-team-head">
          <div>
            <span class="sp-eyebrow">Silverpine AG</span>
            <h2 class="sp-other-team-title">Our Team</h2>
          </div>
          <a href="about-us.html" class="sp-proj-btn">
            <span>About Silverpine</span>
            <span class="arr">&#8599;</span>
          </a>
        </div>
        <div class="sp-other-team-grid">
          {others_html}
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
