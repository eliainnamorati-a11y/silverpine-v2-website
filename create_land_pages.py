import os
import re

BASE_DIR = "/Users/eliainnamorati/Desktop/silverpine website"

with open(os.path.join(BASE_DIR, "contact-us.html"), "r", encoding="utf-8") as f:
    contact_html = f.read()

# Separate template parts
header_end = contact_html.find("</header>") + len("</header>")
footer_start = contact_html.find("<footer")

head_and_header = contact_html[:header_end]
footer_and_scripts = contact_html[footer_start:]

# 1. ENGLISH VERSION
en_meta_title = "Sell Land to Swiss Developer | Direct Land Acquisition | Silverpine"
en_meta_desc = "Silverpine acquires building plots and redevelopment properties directly from owners across Vaud (Nyon, Trélex, La Côte) and Central Switzerland. 100% confidential, commission-free, direct capital."

en_head_and_header = head_and_header
# Update title & meta
en_head_and_header = re.sub(r'<title>.*?</title>', f'<title>{en_meta_title}</title>', en_head_and_header)
en_head_and_header = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{en_meta_desc}"', en_head_and_header)
en_head_and_header = re.sub(r'<meta property="og:title" content="[^"]*"', f'<meta property="og:title" content="{en_meta_title}"', en_head_and_header)
en_head_and_header = re.sub(r'<meta property="og:description" content="[^"]*"', f'<meta property="og:description" content="{en_meta_desc}"', en_head_and_header)
en_head_and_header = re.sub(r'<meta name="twitter:title" content="[^"]*"', f'<meta name="twitter:title" content="{en_meta_title}"', en_head_and_header)
en_head_and_header = re.sub(r'<meta name="twitter:description" content="[^"]*"', f'<meta name="twitter:description" content="{en_meta_desc}"', en_head_and_header)
en_head_and_header = re.sub(r'<link rel="canonical" href="[^"]*" />', '<link rel="canonical" href="land-acquisition.html" />', en_head_and_header)

# Add hreflangs to head
hreflang_tags = '''
<link rel="alternate" hreflang="en" href="https://silverpine.ch/land-acquisition.html" />
<link rel="alternate" hreflang="fr" href="https://silverpine.ch/fr/acquisition-de-terrains.html" />
<link rel="alternate" hreflang="de" href="https://silverpine.ch/de/bauland-verkaufen.html" />
<link rel="alternate" hreflang="x-default" href="https://silverpine.ch/land-acquisition.html" />
'''
en_head_and_header = en_head_and_header.replace('</head>', f'{hreflang_tags}\n</head>')

# Add Land Acquisition link into the header menu
menu_addition_en = '''
<div class="et_pb_text_land_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><a href="land-acquisition.html" style="color:inherit;text-decoration:none;"><h3>Land Acquisition</h3></a></div></div>
'''
en_head_and_header = en_head_and_header.replace(
    '<div class="et_pb_text_7_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><h3>Contact Us</h3></div></div>',
    f'{menu_addition_en}<div class="et_pb_text_7_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><h3>Contact Us</h3></div></div>'
)

# Update language switcher links in header
en_head_and_header = re.sub(r'href="fr/index\.html"', 'href="fr/acquisition-de-terrains.html"', en_head_and_header)
en_head_and_header = re.sub(r'href="de/index\.html"', 'href="de/bauland-verkaufen.html"', en_head_and_header)

en_footer_and_scripts = footer_and_scripts
# Add Land Acquisition into footer links
en_footer_and_scripts = en_footer_and_scripts.replace(
    '<li><a href="contact-us.html">Contact Us</a></li>',
    '<li><a href="land-acquisition.html" style="color:#2ea3f2;font-weight:600;">Land Acquisition</a></li><li><a href="contact-us.html">Contact Us</a></li>'
)

# English Content Body
en_body_content = '''
<div id="et-main-area">
  <div id="main-content">
    <article class="page type-page status-publish hentry">
      
      <!-- HERO SECTION -->
      <section class="sp-land-hero">
        <div class="sp-land-hero-inner">
          <span class="sp-badge">Silverpine Capital &bull; Land Acquisition</span>
          <h1>Sell Your Land Directly to a Swiss Real Estate Developer</h1>
          <p>We acquire building plots, tear-down properties, and development land across Canton de Vaud (District of Nyon, La Côte, Greater Geneva) and Central Switzerland. 100% confidential, commission-free, backed by generational family capital.</p>
          <div class="sp-hero-cta-group">
            <a href="#evaluation-form" class="sp-btn-gold"><i class="fas fa-file-invoice"></i> Request Land Appraisal</a>
            <a href="#acquisition-criteria" class="sp-btn-outline-light">Our Acquisition Criteria</a>
          </div>
        </div>
      </section>

      <!-- TWO-COLUMN PHILOSOPHY -->
      <section class="sp-land-intro-section">
        <div class="container sp-intro-grid">
          <div class="sp-intro-text">
            <span class="text-subtitle">Direct Acquisition &bull; No Intermediaries</span>
            <h2>A Generational, Direct Partner for Landowners</h2>
            <p>Selling building land or an estate with densification potential is a major milestone. Unlike traditional brokers who list properties publicly, <strong>Silverpine acquires land directly as the principal developer and long-term investor</strong>.</p>
            <p>Our company, founded by the Meister family in Nidwalden with active developments across Canton de Vaud, deploys independent family capital. This enables fast, discreet decision-making, direct communication without broker fees, and bespoke transaction structures that honor your land's legacy.</p>
          </div>
          <div class="sp-quote-card">
            <p>"Our capital is patient, our perspective generational, and our mandate uncompromising: to build sustainable value that compounds over decades."</p>
            <div class="sp-author">Stefan Meister</div>
            <div class="sp-role">Founder &amp; President, Silverpine AG</div>
            <div style="margin-top: 20px; display: flex; gap: 18px; border-top: 1px solid #e0e0e0; padding-top: 15px; font-size: 0.88rem; color: #666;">
              <div><strong style="color: #1a1a1a;">0%</strong> Brokerage Fees</div>
              <div>&bull;</div>
              <div><strong style="color: #1a1a1a;">5-7 Days</strong> Initial Feasibility</div>
              <div>&bull;</div>
              <div><strong style="color: #1a1a1a;">100%</strong> Confidential</div>
            </div>
          </div>
        </div>
      </section>

      <!-- 4 ADVANTAGE PILLARS -->
      <section class="sp-advantages-section">
        <div class="container">
          <div class="sp-section-header">
            <span class="text-subtitle">Why Landowners Work Directly With Silverpine</span>
            <h2>The Advantages of Selling Directly to Us</h2>
            <p>We eliminate friction, speculation, and unnecessary commissions by providing a transparent, direct relationship from day one.</p>
          </div>

          <div class="sp-pillars-grid">
            <div class="sp-pillar-card">
              <div class="sp-pillar-icon"><i class="fas fa-user-shield"></i></div>
              <h3>Absolute Discretion</h3>
              <p>No public listings, no intrusive signage, and no neighborhood gossip. We sign a formal Non-Disclosure Agreement (NDA) prior to any cadastral or technical review.</p>
            </div>

            <div class="sp-pillar-card">
              <div class="sp-pillar-icon"><i class="fas fa-chart-line"></i></div>
              <h3>Rigorous Valuation</h3>
              <p>Our in-house architects and zoning specialists analyze the master plan (PGA/PACom) and density coefficients to offer you the true residual market value of your plot.</p>
            </div>

            <div class="sp-pillar-card">
              <div class="sp-pillar-icon"><i class="fas fa-handshake"></i></div>
              <h3>Flexible Deal Models</h3>
              <p>Whether you seek an outright cash sale, a co-development joint venture, or a turnkey swap for a luxury villa in the finished project, we tailor terms to your personal goals.</p>
            </div>

            <div class="sp-pillar-card">
              <div class="sp-pillar-icon"><i class="fas fa-coins"></i></div>
              <h3>Direct Swiss Capital</h3>
              <p>We operate with our own private equity. You do not wait on lengthy institutional credit committees or volatile outside syndicates; decisions are firm and swift.</p>
            </div>
          </div>
        </div>
      </section>

      <!-- CRITERIA SECTION -->
      <section class="sp-criteria-section" id="acquisition-criteria">
        <div class="container">
          <div class="sp-section-header">
            <span class="text-subtitle">Target Regions &bull; Swiss Real Estate</span>
            <h2>Our Land Acquisition Criteria</h2>
            <p>Silverpine actively evaluates land and properties matching the following geographical and physical characteristics:</p>
          </div>

          <div class="sp-criteria-grid">
            <div class="sp-criteria-box">
              <h3><i class="fas fa-map-marker-alt" style="color:#2ea3f2;"></i> Target Cantons &amp; Communes</h3>
              <ul class="sp-criteria-list">
                <li><i class="fas fa-check"></i> <div><strong>Canton de Vaud (District of Nyon &amp; La Côte):</strong> Nyon, Trélex, Givrins, Tannay, Founex, Coppet, Commugny, Mies, Crans-près-Céligny, Saint-Prex, Morges, Rolle, Aubonne, Saint-Cergue.</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Canton de Genève:</strong> Rive Droite, Rive Gauche, and residential municipalities bordering Terre Sainte.</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Central Switzerland (Lake Lucerne):</strong> Canton of Nidwalden (Ennetbürgen, Hergiswil, Stans, Buochs) and prime residential sites in Canton Lucerne.</div></li>
              </ul>
            </div>

            <div class="sp-criteria-box">
              <h3><i class="fas fa-vector-square" style="color:#2ea3f2;"></i> Property &amp; Plot Typologies</h3>
              <ul class="sp-criteria-list">
                <li><i class="fas fa-check"></i> <div><strong>Bare Building Land:</strong> From 800 m² up to 25,000+ m² zoned for residential villas, townhomes, or boutique residences.</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Existing Properties on Large Grounds:</strong> Single-family villas on oversized plots with potential for subdivision, detachment, or densification.</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Teardown or Redevelopment Sites:</strong> Outdated residences, estates requiring complete reconstruction, or commercial sites suitable for residential zoning.</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Master Plan Land (Plan de Quartier):</strong> Plots subject to upcoming communal rezoning or densification mandates.</div></li>
              </ul>
            </div>
          </div>
        </div>
      </section>

      <!-- LAND INTAKE FORM SECTION -->
      <section class="sp-form-section" id="evaluation-form">
        <div class="container">
          <div class="sp-form-container">
            <div class="sp-form-header">
              <span class="sp-badge">Confidential Submission</span>
              <h2>Request a Non-Binding Land Valuation</h2>
              <p>Provide preliminary details regarding your land or property. Stefan Meister and our land acquisition desk will review the parcel and contact you discreetly within 3 to 5 business days.</p>
            </div>

            <form class="sp-land-form" action="contact-us.html" method="POST">
              <div class="sp-form-group">
                <label for="first_name">First Name *</label>
                <input type="text" id="first_name" name="first_name" placeholder="e.g. Jean" required />
              </div>
              <div class="sp-form-group">
                <label for="last_name">Last Name *</label>
                <input type="text" id="last_name" name="last_name" placeholder="e.g. Dupont" required />
              </div>
              <div class="sp-form-group">
                <label for="email">Email Address *</label>
                <input type="email" id="email" name="email" placeholder="e.g. j.dupont@domain.ch" required />
              </div>
              <div class="sp-form-group">
                <label for="phone">Phone Number *</label>
                <input type="tel" id="phone" name="phone" placeholder="e.g. +41 79 000 00 00" required />
              </div>
              <div class="sp-form-group">
                <label for="location">Canton &amp; Municipality *</label>
                <input type="text" id="location" name="location" placeholder="e.g. Trélex (VD), Nyon (VD), Ennetbürgen (NW)" required />
              </div>
              <div class="sp-form-group">
                <label for="parcel_no">Parcel Number (Optional)</label>
                <input type="text" id="parcel_no" name="parcel_no" placeholder="e.g. Parcelle No. 1284" />
              </div>
              <div class="sp-form-group">
                <label for="surface">Approximate Land Surface (m²)</label>
                <input type="number" id="surface" name="surface" placeholder="e.g. 1500" />
              </div>
              <div class="sp-form-group">
                <label for="property_type">Current Property Status</label>
                <select id="property_type" name="property_type">
                  <option value="bare_land">Bare Building Plot (Parcelle nue)</option>
                  <option value="existing_house">Existing House on Large Plot (with subdivision potential)</option>
                  <option value="teardown">Teardown / Outdated Property</option>
                  <option value="agricultural_potential">Agricultural Land with Development Horizon</option>
                  <option value="other">Other / Mixed Property</option>
                </select>
              </div>
              <div class="sp-form-group sp-form-full">
                <label for="deal_preference">Preferred Transaction Type</label>
                <select id="deal_preference" name="deal_preference">
                  <option value="direct_sale">Outright Cash Sale</option>
                  <option value="joint_venture">Joint-Venture Co-Development (Profit Sharing)</option>
                  <option value="property_exchange">Property Exchange / Dation (Swap for a new villa in the project)</option>
                  <option value="advice_needed">Open to Discussion &amp; Feasibility Advice</option>
                </select>
              </div>
              <div class="sp-form-group sp-form-full">
                <label for="notes">Additional Details / Cadastral Notes</label>
                <textarea id="notes" name="notes" rows="4" placeholder="Mention any zoning specifics, topographic details, or timeline preferences..."></textarea>
              </div>
              <div class="sp-form-full sp-checkbox-group">
                <input type="checkbox" id="nda_consent" name="nda_consent" required checked />
                <label for="nda_consent" style="margin-bottom:0; text-transform:none; font-size:0.88rem; color:#b0b7c0;">
                  I request a confidential, non-binding evaluation of my land under strict privacy and non-disclosure standards.
                </label>
              </div>
              <div class="sp-form-actions">
                <button type="submit" class="sp-btn-submit-land"><i class="fas fa-paper-plane" style="margin-right:8px;"></i> Submit Confidential Land Valuation</button>
              </div>
            </form>

            <div class="sp-form-guarantee">
              <p><i class="fas fa-lock" style="color:#2ea3f2; margin-right:6px;"></i> Direct communication with Stefan Meister &bull; Bürgenstockstrasse 52, CH-6373 Ennetbürgen &bull; +41 79 395 49 58 &bull; sales@silverpine.ch</p>
            </div>
          </div>
        </div>
      </section>

      <!-- FAQ SECTION WITH SCHEMA MARKUP -->
      <section class="sp-faq-section">
        <div class="container">
          <div class="sp-section-header">
            <span class="text-subtitle">Land Seller FAQ</span>
            <h2>Frequently Asked Questions for Landowners</h2>
            <p>Everything you need to know about selling land directly to a Swiss property developer.</p>
          </div>

          <div class="sp-faq-container">
            <div class="sp-faq-item">
              <div class="sp-faq-question">Why should I sell directly to Silverpine rather than through a real estate broker?</div>
              <div class="sp-faq-answer">Selling directly to Silverpine eliminates intermediary brokerage commissions (typically 3% to 5% plus VAT). Furthermore, it provides total discretion with no public advertisements, online portals, or neighborhood signs. You negotiate directly with the capitalized decision-maker, ensuring faster closings and customized transaction terms.</div>
            </div>

            <div class="sp-faq-item">
              <div class="sp-faq-question">How do you calculate the value of my building plot?</div>
              <div class="sp-faq-answer">We utilize the standardized Swiss residual land value method (valeur résiduelle / Residualwertmethode). Our architects assess the maximum constructible gross floor area (IUS/IBUS) according to communal zoning regulations (PGA/PACom), projected construction costs, and localized end-sale prices for high-end luxury residences to present you with a competitive, fair market offer.</div>
            </div>

            <div class="sp-faq-item">
              <div class="sp-faq-question">Can I remain in my current home until construction permits are obtained?</div>
              <div class="sp-faq-answer">Yes. Because obtaining architectural permits in Canton de Vaud or Central Switzerland typically requires 12 to 24 months, we frequently structure delayed ownership transfers or free usufruct/occupancy agreements. This allows you to comfortably plan your future residence while securing a guaranteed sale price.</div>
            </div>

            <div class="sp-faq-item">
              <div class="sp-faq-question">Can I exchange my land for a newly built luxury villa in the development?</div>
              <div class="sp-faq-answer">Yes, property swap (dation en paiement / Realabtausch) is an attractive option. You can exchange all or part of your land value for a bespoke, contemporary turnkey villa in the completed estate, often accompanied by favorable Swiss tax treatment on capital gains.</div>
            </div>

            <div class="sp-faq-item">
              <div class="sp-faq-question">What if my land has multiple heirs or complex ownership?</div>
              <div class="sp-faq-answer">We regularly work with family offices, estates (hoiries), and legal representatives. We assist in resolving cadastral disputes, boundary rectifications, and structuring settlements that provide equitable cash liquidity to all parties involved.</div>
            </div>
          </div>
        </div>
      </section>

    </article>
  </div>
</div>

<!-- Structured Data: FAQPage + RealEstateAgent -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebPage",
      "@id": "https://silverpine.ch/land-acquisition.html#webpage",
      "url": "https://silverpine.ch/land-acquisition.html",
      "name": "Sell Land to Swiss Developer | Direct Land Acquisition | Silverpine",
      "description": "Silverpine acquires building plots and redevelopment properties directly from owners across Vaud (Nyon, Trélex, La Côte) and Central Switzerland.",
      "inLanguage": "en-US"
    },
    {
      "@type": "Service",
      "name": "Direct Land Acquisition & Property Development",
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
          {"@type": "AdministrativeArea", "name": "Canton de Genève"},
          {"@type": "AdministrativeArea", "name": "Canton of Nidwalden"}
        ]
      },
      "serviceType": "Real Estate Land Acquisition",
      "description": "Confidential, direct acquisition of building plots and tear-down properties with patient Swiss family capital."
    },
    {
      "@type": "FAQPage",
      "mainEntity": [
        {
          "@type": "Question",
          "name": "Why should I sell directly to Silverpine rather than through a real estate broker?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Selling directly to Silverpine eliminates intermediary brokerage commissions (3% to 5% plus VAT), guarantees total discretion with no public advertisements, and allows direct negotiation with capitalized decision-makers."
          }
        },
        {
          "@type": "Question",
          "name": "How do you calculate the value of my building plot?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "We utilize the standardized Swiss residual land value method, assessing constructible gross floor area (IUS/IBUS), communal zoning (PGA/PACom), and construction costs to provide an equitable, fair-market cash offer."
          }
        },
        {
          "@type": "Question",
          "name": "Can I remain in my current home until construction permits are obtained?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Yes, we frequently structure delayed ownership transfers or free usufruct agreements allowing landowners to remain in place comfortably throughout the permitting phase."
          }
        },
        {
          "@type": "Question",
          "name": "Can I exchange my land for a newly built luxury villa in the development?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Yes, property swap (dation en paiement) is available, enabling landowners to exchange land value for a bespoke turnkey residence in the completed development."
          }
        }
      ]
    }
  ]
}
</script>
'''

full_en_page = en_head_and_header + en_body_content + en_footer_and_scripts

with open(os.path.join(BASE_DIR, "land-acquisition.html"), "w", encoding="utf-8") as f:
    f.write(full_en_page)

print("Created land-acquisition.html successfully!")
