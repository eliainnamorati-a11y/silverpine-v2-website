import os
import re

BASE_DIR = "/Users/eliainnamorati/Desktop/silverpine website"

def update_file(filepath, transform_fn):
    if not os.path.exists(filepath):
        print(f"Skipping {filepath} (not found)")
        return
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    new_content = transform_fn(content)
    if new_content != content:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Updated: {os.path.relpath(filepath, BASE_DIR)}")
    else:
        print(f"No changes needed: {os.path.relpath(filepath, BASE_DIR)}")

# =========================================================================
# 1. UPDATE NAVIGATION & FOOTER FOR EN FILES
# =========================================================================

menu_add_en = '<div class="et_pb_text_land_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><a href="land-acquisition.html" style="color:inherit;text-decoration:none;"><h3>Land Acquisition</h3></a></div></div>'

def add_nav_en(content):
    target = '<div class="et_pb_text_7_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><h3>Contact Us</h3></div></div>'
    if "land-acquisition.html" not in content and target in content:
        content = content.replace(target, f"{menu_add_en}{target}")
    
    # footer link in divi footer
    if '<li><a href="contact-us.html">Contact Us</a></li>' in content and '<li><a href="land-acquisition.html"' not in content:
        content = content.replace(
            '<li><a href="contact-us.html">Contact Us</a></li>',
            '<li><a href="land-acquisition.html" style="color:#2ea3f2;font-weight:600;">Land Acquisition</a></li><li><a href="contact-us.html">Contact Us</a></li>'
        )
    
    # footer link in sp-luxury-footer
    if '<ul class="sp-footer-links">' in content and 'land-acquisition.html' not in content:
        content = content.replace(
            '<li><a href="our-projects.html">All Projects</a></li>',
            '<li><a href="our-projects.html">All Projects</a></li>\n          <li><a href="land-acquisition.html" style="color:#2ea3f2;font-weight:600;">Land Acquisition / Sell Land</a></li>'
        )
    return content

# =========================================================================
# 2. UPDATE NAVIGATION & FOOTER FOR FR FILES
# =========================================================================

menu_add_fr = '<div class="et_pb_text_land_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><a href="acquisition-de-terrains.html" style="color:inherit;text-decoration:none;"><h3>Vendre un terrain</h3></a></div></div>'

def add_nav_fr(content):
    target = '<div class="et_pb_text_7_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><h3>Contact Us</h3></div></div>'
    target_fr = '<div class="et_pb_text_7_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><h3>Nous contacter</h3></div></div>'
    
    if "acquisition-de-terrains.html" not in content:
        if target in content:
            content = content.replace(target, f"{menu_add_fr}{target_fr}")
        elif target_fr in content:
            content = content.replace(target_fr, f"{menu_add_fr}{target_fr}")
            
    if '<li><a href="contact-us.html">Contact Us</a></li>' in content and 'acquisition-de-terrains.html' not in content:
        content = content.replace(
            '<li><a href="contact-us.html">Contact Us</a></li>',
            '<li><a href="acquisition-de-terrains.html" style="color:#2ea3f2;font-weight:600;">Vendre un terrain</a></li><li><a href="contact-us.html">Nous contacter</a></li>'
        )
    return content

# =========================================================================
# 3. UPDATE NAVIGATION & FOOTER FOR DE FILES
# =========================================================================

menu_add_de = '<div class="et_pb_text_land_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><a href="bauland-verkaufen.html" style="color:inherit;text-decoration:none;"><h3>Bauland verkaufen</h3></a></div></div>'

def add_nav_de(content):
    target = '<div class="et_pb_text_7_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><h3>Contact Us</h3></div></div>'
    target_de = '<div class="et_pb_text_7_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><h3>Kontakt</h3></div></div>'
    
    if "bauland-verkaufen.html" not in content:
        if target in content:
            content = content.replace(target, f"{menu_add_de}{target_de}")
        elif target_de in content:
            content = content.replace(target_de, f"{menu_add_de}{target_de}")
            
    if '<li><a href="contact-us.html">Contact Us</a></li>' in content and 'bauland-verkaufen.html' not in content:
        content = content.replace(
            '<li><a href="contact-us.html">Contact Us</a></li>',
            '<li><a href="bauland-verkaufen.html" style="color:#2ea3f2;font-weight:600;">Bauland verkaufen</a></li><li><a href="contact-us.html">Kontakt</a></li>'
        )
    return content


# =========================================================================
# 4. ENHANCE HOMEPAGES (index.html, fr/index.html, de/index.html)
# =========================================================================

en_home_banner = '''
    <!-- LAND ACQUISITION CALLOUT (SEO & HIGH CONVERSION) -->
    <div class="et_pb_section et_section_regular" style="padding: 70px 0; background-color: #ffffff;">
      <div class="container">
        <div class="sp-home-land-banner">
          <div class="sp-home-land-content">
            <span class="sp-badge" style="background: rgba(46,163,242,0.15); border-color: rgba(46,163,242,0.4); color: #8fd1fc;">Land Acquisition &bull; Switzerland</span>
            <h3>Do You Own Land or Property for Development?</h3>
            <p>Silverpine actively acquires building plots, single-family homes with subdivision potential, and tear-down villas across Canton de Vaud (District of Nyon, La Côte, Greater Geneva) and Central Switzerland. We ensure 100% confidentiality, rapid appraisal, and zero broker commissions.</p>
          </div>
          <div style="flex-shrink: 0;">
            <a href="land-acquisition.html" class="sp-btn-gold" style="white-space: nowrap;"><i class="fas fa-handshake"></i> Sell Your Land to Silverpine</a>
          </div>
        </div>
      </div>
    </div>
'''

fr_home_banner = '''
    <!-- ACQUISITION FONCIÈRE (SEO & CONVERSION) -->
    <div class="et_pb_section et_section_regular" style="padding: 70px 0; background-color: #ffffff;">
      <div class="container">
        <div class="sp-home-land-banner">
          <div class="sp-home-land-content">
            <span class="sp-badge" style="background: rgba(46,163,242,0.15); border-color: rgba(46,163,242,0.4); color: #8fd1fc;">Acquisition Foncière &bull; Suisse</span>
            <h3>Vous possédez un terrain constructible ? Vendez directement à Silverpine</h3>
            <p>Vous êtes propriétaire d'une parcelle à bâtir, d'une maison sur grand terrain détachable ou d'une propriété à rénover dans le canton de Vaud (Nyon, Trélex, La Côte) ou en Suisse centrale ? Nous étudions votre bien sans intermédiaire, avec discrétion absolue et prise de décision rapide.</p>
          </div>
          <div style="flex-shrink: 0;">
            <a href="acquisition-de-terrains.html" class="sp-btn-gold" style="white-space: nowrap;"><i class="fas fa-handshake"></i> Vendre votre terrain</a>
          </div>
        </div>
      </div>
    </div>
'''

de_home_banner = '''
    <!-- BAULANDANKAUF (SEO & CONVERSION) -->
    <div class="et_pb_section et_section_regular" style="padding: 70px 0; background-color: #ffffff;">
      <div class="container">
        <div class="sp-home-land-banner">
          <div class="sp-home-land-content">
            <span class="sp-badge" style="background: rgba(46,163,242,0.15); border-color: rgba(46,163,242,0.4); color: #8fd1fc;">Baulandankauf &bull; Schweiz</span>
            <h3>Besitzen Sie Bauland? Verkaufen Sie direkt an Silverpine</h3>
            <p>Besitzen Sie ein Baugrundstück, eine Liegenschaft mit Teilungspotenzial oder ein Abbruchobjekt im Kanton Waadt (Nyon, Genfersee) oder in der Zentralschweiz (Nidwalden, Luzern)? Wir kaufen direkt als Schweizer Bauträger – provisionsfrei, diskret und mit kurzen Entscheidungswegen.</p>
          </div>
          <div style="flex-shrink: 0;">
            <a href="bauland-verkaufen.html" class="sp-btn-gold" style="white-space: nowrap;"><i class="fas fa-handshake"></i> Bauland an Silverpine verkaufen</a>
          </div>
        </div>
      </div>
    </div>
'''

def enhance_index_en(content):
    content = add_nav_en(content)
    # Title & Meta
    content = re.sub(r'<title>.*?</title>', '<title>Silverpine | Swiss Real Estate Developer &amp; Land Acquisition (Vaud &amp; Central Switzerland)</title>', content)
    content = re.sub(
        r'<meta name="description" content="[^"]*"',
        '<meta name="description" content="Silverpine is a Swiss real estate developer delivering luxury residential developments across Canton de Vaud (Nyon, Trélex) and Central Switzerland, and acquiring building land directly from owners."',
        content
    )
    # Add hreflangs if missing
    if 'hreflang="fr"' not in content:
        hl = '''<link rel="alternate" hreflang="en" href="https://silverpine.ch/index.html" />
<link rel="alternate" hreflang="fr" href="https://silverpine.ch/fr/index.html" />
<link rel="alternate" hreflang="de" href="https://silverpine.ch/de/index.html" />
<link rel="alternate" hreflang="x-default" href="https://silverpine.ch/index.html" />'''
        content = content.replace('</head>', f'{hl}\n</head>')
    
    # Add home banner before Instagram
    if "sp-home-land-banner" not in content:
        target = '<div class="et_pb_section et_pb_section_instagram'
        if target in content:
            content = content.replace(target, f"{en_home_banner}\n    {target}")
    return content

def enhance_index_fr(content):
    content = add_nav_fr(content)
    content = re.sub(r'<title>.*?</title>', '<title>Silverpine | Promoteur Immobilier Suisse Romande &amp; Achat de Terrains (Vaud &amp; Genève)</title>', content)
    content = re.sub(
        r'<meta name="description" content="[^"]*"',
        '<meta name="description" content="Silverpine est un promoteur immobilier suisse de référence. Développement de villas haut de gamme dans le canton de Vaud (Nyon, Trélex) et achat direct de terrains constructibles sans agence."',
        content
    )
    if 'hreflang="fr"' not in content:
        hl = '''<link rel="alternate" hreflang="en" href="https://silverpine.ch/index.html" />
<link rel="alternate" hreflang="fr" href="https://silverpine.ch/fr/index.html" />
<link rel="alternate" hreflang="de" href="https://silverpine.ch/de/index.html" />
<link rel="alternate" hreflang="x-default" href="https://silverpine.ch/index.html" />'''
        content = content.replace('</head>', f'{hl}\n</head>')
    if "sp-home-land-banner" not in content:
        target = '<div class="et_pb_section et_pb_section_instagram'
        if target in content:
            content = content.replace(target, f"{fr_home_banner}\n    {target}")
        else:
            # fallback before footer
            content = content.replace('<footer', f'{fr_home_banner}\n<footer')
    return content

def enhance_index_de(content):
    content = add_nav_de(content)
    content = re.sub(r'<title>.*?</title>', '<title>Silverpine | Schweizer Immobilienentwickler &amp; Baulandankauf (Genfersee &amp; Zentralschweiz)</title>', content)
    content = re.sub(
        r'<meta name="description" content="[^"]*"',
        '<meta name="description" content="Silverpine realisiert exklusive Neubauprojekte im Kanton Waadt (Nyon, Trélex) und der Zentralschweiz und kauft Bauland direkt und provisionsfrei von Eigentümern."',
        content
    )
    if 'hreflang="de"' not in content:
        hl = '''<link rel="alternate" hreflang="en" href="https://silverpine.ch/index.html" />
<link rel="alternate" hreflang="fr" href="https://silverpine.ch/fr/index.html" />
<link rel="alternate" hreflang="de" href="https://silverpine.ch/de/index.html" />
<link rel="alternate" hreflang="x-default" href="https://silverpine.ch/index.html" />'''
        content = content.replace('</head>', f'{hl}\n</head>')
    if "sp-home-land-banner" not in content:
        target = '<div class="et_pb_section et_pb_section_instagram'
        if target in content:
            content = content.replace(target, f"{de_home_banner}\n    {target}")
        else:
            content = content.replace('<footer', f'{de_home_banner}\n<footer')
    return content

# =========================================================================
# 5. ENHANCE PROJECTS PAGES (our-projects.html, fr, de)
# =========================================================================

def enhance_projects_en(content):
    content = add_nav_en(content)
    content = re.sub(r'<title>.*?</title>', '<title>New Residential Developments Canton de Vaud &amp; Central Switzerland | Silverpine</title>', content)
    content = re.sub(
        r'<meta name="description" content="[^"]*"',
        '<meta name="description" content="Discover luxury residential developments by Silverpine across Canton de Vaud (Trélex, Nyon, Givrins, Tannay) and Central Switzerland. Contemporary architecture, prime locations."',
        content
    )
    # Add regional context intro if present
    intro_old = "Each property is designed with a unique resident in mind, ensuring a perfect fit for every lifestyle."
    intro_new = "Silverpine develops prestigious residential properties across Switzerland, with a focused presence in Canton de Vaud (District of Nyon, La Côte, Greater Geneva) and Central Switzerland. From luxury contemporary villas in Trélex and Nyon to historic estates in Coinsins, our projects combine architectural precision, sustainability, and enduring value."
    if intro_old in content:
        content = content.replace(intro_old, intro_new)
    return content

def enhance_projects_fr(content):
    content = add_nav_fr(content)
    content = re.sub(r'<title>.*?</title>', '<title>Promotions Immobilières Neuves La Côte &amp; Vaud | Villas d\'Exception | Silverpine</title>', content)
    content = re.sub(
        r'<meta name="description" content="[^"]*"',
        '<meta name="description" content="Découvrez les promotions immobilières et villas d\'architecte développées par Silverpine dans le canton de Vaud (Trélex, Nyon, Givrins, Tannay). Emplacements d\'exception et finitions de prestige."',
        content
    )
    intro_old = "Chaque propriété est conçue en pensant à un résident unique, garantissant ainsi une parfaite adéquation avec chaque style de vie."
    intro_new = "Silverpine conçoit et développe des promotions résidentielles d'exception en Suisse, avec un ancrage privilégié sur La Côte vaudoise (District de Nyon, Trélex, Givrins, Tannay, Coinsins) et en Suisse centrale. Nos réalisations conjuguent architecture contemporaine épurée, haute performance énergétique et intégration paysagère soignée."
    if intro_old in content:
        content = content.replace(intro_old, intro_new)
    return content

def enhance_projects_de(content):
    content = add_nav_de(content)
    content = re.sub(r'<title>.*?</title>', '<title>Neubauprojekte Genfersee &amp; Kanton Waadt | Exklusive Villen Nyon &amp; Trélex | Silverpine</title>', content)
    content = re.sub(
        r'<meta name="description" content="[^"]*"',
        '<meta name="description" content="Entdecken Sie anspruchsvolle Neubauprojekte und Luxusvillen von Silverpine im Kanton Waadt (Trélex, Nyon, Givrins, Tannay) und der Zentralschweiz. Zeitlose Schweizer Architektur."',
        content
    )
    intro_old = "Jede Immobilie wird mit Blick auf den jeweiligen Bewohner entworfen, um sicherzustellen, dass sie perfekt zu jedem Lebensstil passt."
    intro_new = "Silverpine entwickelt und realisiert anspruchsvolle Neubauprojekte in der Schweiz mit klarem Fokus auf die Region Genfersee / La Côte (Bezirk Nyon, Trélex, Givrins, Tannay) sowie die Zentralschweiz. Unsere Projekte vereinen moderne Architektur, hohe Bauqualität und nachhaltigen Werterhalt."
    if intro_old in content:
        content = content.replace(intro_old, intro_new)
    return content

# =========================================================================
# 6. ENHANCE PROJECT DETAILS (Domaine de Bellevue & Villas du Vallon)
# =========================================================================

def enhance_domaine_en(content):
    content = add_nav_en(content)
    content = re.sub(r'<title>.*?</title>', '<title>Domaine de Bellevue Trélex | 8 Luxury Villas for Sale Vaud | Silverpine</title>', content)
    content = re.sub(
        r'<meta name="description" content="[^"]*"',
        '<meta name="description" content="Domaine de Bellevue in Trélex (Vaud): an exclusive residential estate of 8 contemporary luxury villas with private gardens, minutes from Nyon, Geneva, and international schools."',
        content
    )
    return content

def enhance_domaine_fr(content):
    content = add_nav_fr(content)
    content = re.sub(r'<title>.*?</title>', '<title>Domaine de Bellevue Trélex | 8 Villas Neuves de Haut Standing Vaud | Silverpine</title>', content)
    content = re.sub(
        r'<meta name="description" content="[^"]*"',
        '<meta name="description" content="Domaine de Bellevue à Trélex (Vaud) : promotion résidentielle de 8 villas contemporaines de haut standing, vastes jardins privatifs et calme absolu à quelques minutes de Nyon et Genève."',
        content
    )
    return content

def enhance_domaine_de(content):
    content = add_nav_de(content)
    content = re.sub(r'<title>.*?</title>', '<title>Domaine de Bellevue Trélex | 8 Exklusive Neubauvillen Kanton Waadt | Silverpine</title>', content)
    content = re.sub(
        r'<meta name="description" content="[^"]*"',
        '<meta name="description" content="Domaine de Bellevue in Trélex (Kanton Waadt): Exklusives Wohnensemble aus 8 modernen Luxusvillen mit Privatgärten in ruhiger Bestlage nahe Nyon und Genf."',
        content
    )
    return content

def enhance_villas_en(content):
    content = add_nav_en(content)
    content = re.sub(r'<title>.*?</title>', '<title>Villas du Vallon Nyon | Luxury Contemporary Villas Lake Geneva | Silverpine</title>', content)
    content = re.sub(
        r'<meta name="description" content="[^"]*"',
        '<meta name="description" content="Villas du Vallon in Nyon (Vaud): two exclusive contemporary villas nestled in serene nature by the river, minutes from Nyon city center and Lake Geneva."',
        content
    )
    return content

def enhance_villas_fr(content):
    content = add_nav_fr(content)
    content = re.sub(r'<title>.*?</title>', '<title>Villas du Vallon Nyon | Villas Neuves de Prestige au Calme | Silverpine</title>', content)
    content = re.sub(
        r'<meta name="description" content="[^"]*"',
        '<meta name="description" content="Villas du Vallon à Nyon (Vaud) : deux villas contemporaines d\'exception au cœur de Nyon, alliant sérénité au bord de la rivière et proximité immédiate du lac Léman."',
        content
    )
    return content

def enhance_villas_de(content):
    content = add_nav_de(content)
    content = re.sub(r'<title>.*?</title>', '<title>Villas du Vallon Nyon | Exklusive Luxusvillen am Flussufer | Silverpine</title>', content)
    content = re.sub(
        r'<meta name="description" content="[^"]*"',
        '<meta name="description" content="Villas du Vallon in Nyon (Kanton Waadt): Zwei aussergewöhnliche moderne Villen im Herzen von Nyon in idyllischer Flusslage nahe dem Genfersee."',
        content
    )
    return content

# =========================================================================
# 7. EXECUTE ALL UPDATES
# =========================================================================

# Homepages
update_file(os.path.join(BASE_DIR, "index.html"), enhance_index_en)
update_file(os.path.join(BASE_DIR, "fr", "index.html"), enhance_index_fr)
update_file(os.path.join(BASE_DIR, "de", "index.html"), enhance_index_de)

# Projects
update_file(os.path.join(BASE_DIR, "our-projects.html"), enhance_projects_en)
update_file(os.path.join(BASE_DIR, "fr", "our-projects.html"), enhance_projects_fr)
update_file(os.path.join(BASE_DIR, "de", "our-projects.html"), enhance_projects_de)

# Project details
update_file(os.path.join(BASE_DIR, "domaine-de-bellevue.html"), enhance_domaine_en)
update_file(os.path.join(BASE_DIR, "fr", "domaine-de-bellevue.html"), enhance_domaine_fr)
update_file(os.path.join(BASE_DIR, "de", "domaine-de-bellevue.html"), enhance_domaine_de)

update_file(os.path.join(BASE_DIR, "villas-de-vallon.html"), enhance_villas_en)
update_file(os.path.join(BASE_DIR, "fr", "villas-de-vallon.html"), enhance_villas_fr)
update_file(os.path.join(BASE_DIR, "de", "villas-de-vallon.html"), enhance_villas_de)

# Other pages (About, Contact)
update_file(os.path.join(BASE_DIR, "about-us.html"), add_nav_en)
update_file(os.path.join(BASE_DIR, "fr", "about-us.html"), add_nav_fr)
update_file(os.path.join(BASE_DIR, "de", "about-us.html"), add_nav_de)

update_file(os.path.join(BASE_DIR, "contact-us.html"), add_nav_en)
update_file(os.path.join(BASE_DIR, "fr", "contact-us.html"), add_nav_fr)
update_file(os.path.join(BASE_DIR, "de", "contact-us.html"), add_nav_de)

print("All page updates completed successfully!")
