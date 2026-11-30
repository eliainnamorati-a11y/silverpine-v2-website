import os
import re

BASE_DIR = "/Users/eliainnamorati/Desktop/silverpine website"

# =========================================================================
# 2. FRENCH VERSION (fr/acquisition-de-terrains.html)
# =========================================================================

with open(os.path.join(BASE_DIR, "fr", "contact-us.html"), "r", encoding="utf-8") as f:
    fr_contact = f.read()

fr_header_end = fr_contact.find("</header>") + len("</header>")
fr_footer_start = fr_contact.find("<footer")

fr_head_and_header = fr_contact[:fr_header_end]
fr_footer_and_scripts = fr_contact[fr_footer_start:]

fr_meta_title = "Vente de Terrain Promoteur Vaud & Suisse | Acquisition Directe | Silverpine"
fr_meta_desc = "Silverpine achète directement des terrains constructibles et propriétés à bâtir dans le canton de Vaud (Nyon, Trélex, La Côte) et en Suisse centrale. Discrétion absolue, sans frais d'agence."

fr_head_and_header = re.sub(r'<title>.*?</title>', f'<title>{fr_meta_title}</title>', fr_head_and_header)
fr_head_and_header = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{fr_meta_desc}"', fr_head_and_header)
fr_head_and_header = re.sub(r'<meta property="og:title" content="[^"]*"', f'<meta property="og:title" content="{fr_meta_title}"', fr_head_and_header)
fr_head_and_header = re.sub(r'<meta property="og:description" content="[^"]*"', f'<meta property="og:description" content="{fr_meta_desc}"', fr_head_and_header)
fr_head_and_header = re.sub(r'<meta name="twitter:title" content="[^"]*"', f'<meta name="twitter:title" content="{fr_meta_title}"', fr_head_and_header)
fr_head_and_header = re.sub(r'<meta name="twitter:description" content="[^"]*"', f'<meta name="twitter:description" content="{fr_meta_desc}"', fr_head_and_header)
fr_head_and_header = re.sub(r'<link rel="canonical" href="[^"]*" />', '<link rel="canonical" href="https://silverpine.ch/fr/acquisition-de-terrains.html" />', fr_head_and_header)

fr_hreflangs = '''
<link rel="alternate" hreflang="en" href="https://silverpine.ch/land-acquisition.html" />
<link rel="alternate" hreflang="fr" href="https://silverpine.ch/fr/acquisition-de-terrains.html" />
<link rel="alternate" hreflang="de" href="https://silverpine.ch/de/bauland-verkaufen.html" />
<link rel="alternate" hreflang="x-default" href="https://silverpine.ch/land-acquisition.html" />
'''
fr_head_and_header = fr_head_and_header.replace('</head>', f'{fr_hreflangs}\n</head>')

# Add French menu link
menu_addition_fr = '''
<div class="et_pb_text_land_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><a href="acquisition-de-terrains.html" style="color:inherit;text-decoration:none;"><h3>Vendre un terrain</h3></a></div></div>
'''
fr_head_and_header = fr_head_and_header.replace(
    '<div class="et_pb_text_7_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><h3>Contact Us</h3></div></div>',
    f'{menu_addition_fr}<div class="et_pb_text_7_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><h3>Nous contacter</h3></div></div>'
)

# Update language switchers in FR header
fr_head_and_header = re.sub(r'href="\.\./index\.html"', 'href="../land-acquisition.html"', fr_head_and_header)
fr_head_and_header = re.sub(r'href="\.\./de/index\.html"', 'href="../de/bauland-verkaufen.html"', fr_head_and_header)

fr_footer_and_scripts = fr_footer_and_scripts.replace(
    '<li><a href="contact-us.html">Contact Us</a></li>',
    '<li><a href="acquisition-de-terrains.html" style="color:#2ea3f2;font-weight:600;">Vendre un terrain</a></li><li><a href="contact-us.html">Nous contacter</a></li>'
)

fr_body_content = '''
<div id="et-main-area">
  <div id="main-content">
    <article class="page type-page status-publish hentry">
      
      <!-- HERO SECTION -->
      <section class="sp-land-hero">
        <div class="sp-land-hero-inner">
          <span class="sp-badge">Silverpine Capital &bull; Acquisition Foncière</span>
          <h1>Vendez votre terrain directement à un promoteur immobilier suisse</h1>
          <p>Nous acquérons des parcelles constructibles, des propriétés à fort potentiel de densification et des terrains à réaménager dans le canton de Vaud (District de Nyon, La Côte, Grand Genève) et en Suisse centrale. Transaction directe, discrétion absolue et sans frais d'agence.</p>
          <div class="sp-hero-cta-group">
            <a href="#evaluation-form" class="sp-btn-gold"><i class="fas fa-file-invoice"></i> Demander une estimation foncière</a>
            <a href="#acquisition-criteria" class="sp-btn-outline-light">Nos critères d'acquisition</a>
          </div>
        </div>
      </section>

      <!-- TWO-COLUMN PHILOSOPHY -->
      <section class="sp-land-intro-section">
        <div class="container sp-intro-grid">
          <div class="sp-intro-text">
            <span class="text-subtitle">Acquisition Directe &bull; Aucun Intermédiaire</span>
            <h2>Un partenaire patrimonial et direct pour les propriétaires</h2>
            <p>La vente d'un terrain à bâtir ou d'une propriété avec réserve de droits à bâtir est une étape décisive. À la différence des courtiers qui diffusent publiquement votre bien, <strong>Silverpine intervient directement comme acquéreur et développeur principal</strong>.</p>
            <p>Société familiale suisse fondée par la famille Meister, basée en Suisse centrale avec des développements majeurs dans le canton de Vaud (Trélex, Nyon, Givrins), nous investissons des capitaux propres pérennes. Ce modèle garantit une prise de décision rapide, des solutions sur mesure (vente comptant, dation en paiement, co-développement) et le plus grand respect de votre patrimoine.</p>
          </div>
          <div class="sp-quote-card">
            <p>"Nos capitaux sont patients, notre perspective est générationnelle et notre exigence sans compromis : créer une valeur durable qui traverse les décennies."</p>
            <div class="sp-author">Stefan Meister</div>
            <div class="sp-role">Fondateur &amp; Président, Silverpine SA</div>
            <div style="margin-top: 20px; display: flex; gap: 18px; border-top: 1px solid #e0e0e0; padding-top: 15px; font-size: 0.88rem; color: #666;">
              <div><strong style="color: #1a1a1a;">0%</strong> Frais de courtage</div>
              <div>&bull;</div>
              <div><strong style="color: #1a1a1a;">5-7 Jours</strong> Étude de faisabilité</div>
              <div>&bull;</div>
              <div><strong style="color: #1a1a1a;">100%</strong> Discrétion absolue</div>
            </div>
          </div>
        </div>
      </section>

      <!-- 4 ADVANTAGE PILLARS -->
      <section class="sp-advantages-section">
        <div class="container">
          <div class="sp-section-header">
            <span class="text-subtitle">Pourquoi collaborer directement avec Silverpine</span>
            <h2>Les atouts d'une transaction directe avec notre groupe</h2>
            <p>Nous supprimons les intermédiaires, les clauses spéculatives et les commissions inutiles pour vous offrir une relation transparente et sécurisée.</p>
          </div>

          <div class="sp-pillars-grid">
            <div class="sp-pillar-card">
              <div class="sp-pillar-icon"><i class="fas fa-user-shield"></i></div>
              <h3>Confidentialité Totale</h3>
              <p>Aucune publication en ligne, aucun panneau invasif, aucune divulgation auprès du voisinage. Nous formalisons un accord de confidentialité (NDA) avant toute étude cadastrale.</p>
            </div>

            <div class="sp-pillar-card">
              <div class="sp-pillar-icon"><i class="fas fa-chart-line"></i></div>
              <h3>Valorisation Résiduelle Optimale</h3>
              <p>Nos architectes et urbanistes étudient le plan d'affectation communal (PGA/PACom) et les indices d'utilisation (IBUS/IUS) afin d'offrir la réelle valeur de marché de votre parcelle.</p>
            </div>

            <div class="sp-pillar-card">
              <div class="sp-pillar-icon"><i class="fas fa-handshake"></i></div>
              <h3>Modalités Contractuelles Flexibles</h3>
              <p>Vente comptant classique, partenariat en co-développement avec partage de plus-value, ou dation en paiement (échange contre une villa contemporaine de standing dans le projet).</p>
            </div>

            <div class="sp-pillar-card">
              <div class="sp-pillar-icon"><i class="fas fa-coins"></i></div>
              <h3>Fonds Propres Suisses Dédiés</h3>
              <p>Nous engageons nos propres capitaux familiaux. Vous ne subissez pas les lenteurs des comités bancaires ou de syndicats financiers externes ; nos engagements sont fermes.</p>
            </div>
          </div>
        </div>
      </section>

      <!-- CRITERIA SECTION -->
      <section class="sp-criteria-section" id="acquisition-criteria">
        <div class="container">
          <div class="sp-section-header">
            <span class="text-subtitle">Périmètre Géographique &bull; Immobilier Suisse</span>
            <h2>Nos critères de recherche foncière</h2>
            <p>Silverpine étudie activement les opportunités répondant aux caractéristiques suivantes :</p>
          </div>

          <div class="sp-criteria-grid">
            <div class="sp-criteria-box">
              <h3><i class="fas fa-map-marker-alt" style="color:#2ea3f2;"></i> Cantons &amp; Communes Prioritaires</h3>
              <ul class="sp-criteria-list">
                <li><i class="fas fa-check"></i> <div><strong>Canton de Vaud (District de Nyon &amp; La Côte) :</strong> Nyon, Trélex, Givrins, Tannay, Founex, Coppet, Commugny, Mies, Crans-près-Céligny, Saint-Prex, Morges, Rolle, Aubonne, Saint-Cergue.</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Canton de Genève :</strong> Rive Droite, Rive Gauche, communes limitrophes de la Terre Sainte.</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Suisse Centrale (Lac des Quatre-Cantons) :</strong> Canton de Nidwald (Ennetbürgen, Hergiswil, Stans, Buochs) et localités résidentielles de Lucerne.</div></li>
              </ul>
            </div>

            <div class="sp-criteria-box">
              <h3><i class="fas fa-vector-square" style="color:#2ea3f2;"></i> Typologies de Parcelles &amp; Propriétés</h3>
              <ul class="sp-criteria-list">
                <li><i class="fas fa-check"></i> <div><strong>Terrains à bâtir nus :</strong> Dès 800 m² jusqu'à plus de 25'000 m² en zone d'habitation (villas, faible ou moyenne densité).</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Propriétés sur grandes parcelles :</strong> Maisons individuelles avec vaste jardin permettant un détachement de parcelle ou une densification harmonieuse.</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Biens à réhabiliter ou démolir :</strong> Propriétés anciennes nécessitant une requalification résidentielle haut de gamme.</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Terrains sous Plan de Quartier :</strong> Parcelles faisant l'objet d'une planification d'affectation communale ou cantonale.</div></li>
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
              <span class="sp-badge">Transmission Confidentielle</span>
              <h2>Demandez une estimation confidentielle de votre terrain</h2>
              <p>Renseignez les données préliminaires relatives à votre bien. Stefan Meister et notre équipe de développement examineront votre parcelle et prendront contact sous 3 à 5 jours ouvrés.</p>
            </div>

            <form class="sp-land-form" action="../contact-us.html" method="POST">
              <div class="sp-form-group">
                <label for="first_name">Prénom *</label>
                <input type="text" id="first_name" name="first_name" placeholder="ex. Jean" required />
              </div>
              <div class="sp-form-group">
                <label for="last_name">Nom *</label>
                <input type="text" id="last_name" name="last_name" placeholder="ex. Dupont" required />
              </div>
              <div class="sp-form-group">
                <label for="email">Adresse Email *</label>
                <input type="email" id="email" name="email" placeholder="ex. j.dupont@bluewin.ch" required />
              </div>
              <div class="sp-form-group">
                <label for="phone">Numéro de Téléphone *</label>
                <input type="tel" id="phone" name="phone" placeholder="ex. +41 79 123 45 67" required />
              </div>
              <div class="sp-form-group">
                <label for="location">Canton &amp; Commune *</label>
                <input type="text" id="location" name="location" placeholder="ex. Trélex (VD), Nyon (VD), Ennetbürgen (NW)" required />
              </div>
              <div class="sp-form-group">
                <label for="parcel_no">Numéro de Parcelle (Facultatif)</label>
                <input type="text" id="parcel_no" name="parcel_no" placeholder="ex. Parcelle No. 1284" />
              </div>
              <div class="sp-form-group">
                <label for="surface">Surface Approximative du Terrain (m²)</label>
                <input type="number" id="surface" name="surface" placeholder="ex. 1800" />
              </div>
              <div class="sp-form-group">
                <label for="property_type">État Actuel du Bien</label>
                <select id="property_type" name="property_type">
                  <option value="bare_land">Parcelle constructible nue</option>
                  <option value="existing_house">Maison existante avec grand terrain (potentiel de division)</option>
                  <option value="teardown">Propriété à démolir / vétuste</option>
                  <option value="agricultural_potential">Terrain avec perspective de mise en zone</option>
                  <option value="other">Autre situation spécifique</option>
                </select>
              </div>
              <div class="sp-form-group sp-form-full">
                <label for="deal_preference">Type de Transaction Envisagé</label>
                <select id="deal_preference" name="deal_preference">
                  <option value="direct_sale">Vente comptant classique</option>
                  <option value="joint_venture">Partenariat de co-développement (intéressement à la plus-value)</option>
                  <option value="property_exchange">Dation en paiement (échange contre une villa neuve dans le projet)</option>
                  <option value="advice_needed">Ouvert à l'échange &amp; conseil préalable</option>
                </select>
              </div>
              <div class="sp-form-group sp-form-full">
                <label for="notes">Informations complémentaires &amp; remarques</label>
                <textarea id="notes" name="notes" rows="4" placeholder="Précisez tout élément utile (droits de passage, servitudes, calendrier de vente envisagé)..."></textarea>
              </div>
              <div class="sp-form-full sp-checkbox-group">
                <input type="checkbox" id="nda_consent" name="nda_consent" required checked />
                <label for="nda_consent" style="margin-bottom:0; text-transform:none; font-size:0.88rem; color:#b0b7c0;">
                  Je demande une étude préalable sans engagement, sous réserve d'une confidentialité mutuelle absolue.
                </label>
              </div>
              <div class="sp-form-actions">
                <button type="submit" class="sp-btn-submit-land"><i class="fas fa-paper-plane" style="margin-right:8px;"></i> Transmettre pour estimation foncière</button>
              </div>
            </form>

            <div class="sp-form-guarantee">
              <p><i class="fas fa-lock" style="color:#2ea3f2; margin-right:6px;"></i> Contact direct avec Stefan Meister &bull; Bürgenstockstrasse 52, CH-6373 Ennetbürgen &bull; +41 79 395 49 58 &bull; sales@silverpine.ch</p>
            </div>
          </div>
        </div>
      </section>

      <!-- FAQ SECTION -->
      <section class="sp-faq-section">
        <div class="container">
          <div class="sp-section-header">
            <span class="text-subtitle">Foire Aux Questions</span>
            <h2>Questions fréquentes des propriétaires de terrain</h2>
            <p>Tout ce qu'il faut savoir pour valoriser votre patrimoine avec un promoteur suisse de référence.</p>
          </div>

          <div class="sp-faq-container">
            <div class="sp-faq-item">
              <div class="sp-faq-question">Pourquoi vendre directement à Silverpine plutôt que par un courtier ?</div>
              <div class="sp-faq-answer">La vente directe à Silverpine vous évite les commissions de courtage (généralement 3% à 5% + TVA). Elle garantit également une discrétion absolue sans affichage public ni diffusion sur les portails internet. Vous échangez directement avec les investisseurs et décideurs, ce qui accélère la conclusion de l'acte notarié.</div>
            </div>

            <div class="sp-faq-item">
              <div class="sp-faq-question">Comment déterminez-vous le prix d'achat d'un terrain ?</div>
              <div class="sp-faq-answer">Nous appliquons la méthode reconnue de la valeur résiduelle du terrain. Nos équipes évaluent les surfaces brutes de plancher réalisables selon le règlement communal (PGA/PACom), les coûts prévisionnels de construction (CFC) et les prix de vente finaux du marché résidentiel haut de gamme afin de vous soumettre une offre au prix juste du marché.</div>
            </div>

            <div class="sp-faq-item">
              <div class="sp-faq-question">Puis-je continuer à habiter ma maison jusqu'à l'obtention du permis de construire ?</div>
              <div class="sp-faq-answer">Tout à fait. Les démarches d'autorisation de construire prenant généralement 12 à 24 mois dans le canton de Vaud, nous convenons régulièrement d'un transfert de propriété échelonné ou d'un droit d'habitation différé, vous permettant d'organiser sereinement votre déménagement.</div>
            </div>

            <div class="sp-faq-item">
              <div class="sp-faq-question">Puis-je échanger mon terrain contre une villa neuve dans le projet ?</div>
              <div class="sp-faq-answer">Oui, la dation en paiement est une formule fréquente et avantageuse. Vous pouvez convertir tout ou partie de la valeur de votre terrain contre une villa contemporaine clé en main au sein du futur domaine, bénéficiant souvent d'une optimisation fiscale sur le gain immobilier.</div>
            </div>

            <div class="sp-faq-item">
              <div class="sp-faq-question">Que faire en cas d'indivision ou de succession complexe ?</div>
              <div class="sp-faq-answer">Nous avons l'habitude de collaborer avec des hoiries, des notaires et des conseillers patrimoniaux. Nous facilitons le dénouement des successions en proposant des liquidités immédiates ou des solutions équitables entre cohéritiers.</div>
            </div>
          </div>
        </div>
      </section>

    </article>
  </div>
</div>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebPage",
      "@id": "https://silverpine.ch/fr/acquisition-de-terrains.html#webpage",
      "url": "https://silverpine.ch/fr/acquisition-de-terrains.html",
      "name": "Vente de Terrain Promoteur Vaud & Suisse | Acquisition Directe | Silverpine",
      "description": "Silverpine achète directement des terrains constructibles et propriétés à bâtir dans le canton de Vaud (Nyon, Trélex, La Côte) et en Suisse centrale.",
      "inLanguage": "fr-CH"
    },
    {
      "@type": "Service",
      "name": "Acquisition Foncière & Développement Résidentiel",
      "provider": {
        "@type": "RealEstateAgent",
        "name": "Silverpine SA",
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
          {"@type": "AdministrativeArea", "name": "Canton de Genève"}
        ]
      }
    }
  ]
}
</script>
'''

full_fr_page = fr_head_and_header + fr_body_content + fr_footer_and_scripts

with open(os.path.join(BASE_DIR, "fr", "acquisition-de-terrains.html"), "w", encoding="utf-8") as f:
    f.write(full_fr_page)

print("Created fr/acquisition-de-terrains.html successfully!")


# =========================================================================
# 3. GERMAN VERSION (de/bauland-verkaufen.html)
# =========================================================================

with open(os.path.join(BASE_DIR, "de", "contact-us.html"), "r", encoding="utf-8") as f:
    de_contact = f.read()

de_header_end = de_contact.find("</header>") + len("</header>")
de_footer_start = de_contact.find("<footer")

de_head_and_header = de_contact[:de_header_end]
de_footer_and_scripts = de_contact[de_footer_start:]

de_meta_title = "Bauland verkaufen Schweiz | Baulandankauf & Projektentwicklung | Silverpine"
de_meta_desc = "Silverpine kauft Bauland, entwicklungsfähige Grundstücke und Abbruchobjekte im Kanton Waadt (Nyon, Genfersee) und der Zentralschweiz. 100% diskret, direkt und provisionsfrei."

de_head_and_header = re.sub(r'<title>.*?</title>', f'<title>{de_meta_title}</title>', de_head_and_header)
de_head_and_header = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{de_meta_desc}"', de_head_and_header)
de_head_and_header = re.sub(r'<meta property="og:title" content="[^"]*"', f'<meta property="og:title" content="{de_meta_title}"', de_head_and_header)
de_head_and_header = re.sub(r'<meta property="og:description" content="[^"]*"', f'<meta property="og:description" content="{de_meta_desc}"', de_head_and_header)
de_head_and_header = re.sub(r'<meta name="twitter:title" content="[^"]*"', f'<meta name="twitter:title" content="{de_meta_title}"', de_head_and_header)
de_head_and_header = re.sub(r'<meta name="twitter:description" content="[^"]*"', f'<meta name="twitter:description" content="{de_meta_desc}"', de_head_and_header)
de_head_and_header = re.sub(r'<link rel="canonical" href="[^"]*" />', '<link rel="canonical" href="https://silverpine.ch/de/bauland-verkaufen.html" />', de_head_and_header)

de_hreflangs = '''
<link rel="alternate" hreflang="en" href="https://silverpine.ch/land-acquisition.html" />
<link rel="alternate" hreflang="fr" href="https://silverpine.ch/fr/acquisition-de-terrains.html" />
<link rel="alternate" hreflang="de" href="https://silverpine.ch/de/bauland-verkaufen.html" />
<link rel="alternate" hreflang="x-default" href="https://silverpine.ch/land-acquisition.html" />
'''
de_head_and_header = de_head_and_header.replace('</head>', f'{de_hreflangs}\n</head>')

# Add German menu link
menu_addition_de = '''
<div class="et_pb_text_land_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><a href="bauland-verkaufen.html" style="color:inherit;text-decoration:none;"><h3>Bauland verkaufen</h3></a></div></div>
'''
de_head_and_header = de_head_and_header.replace(
    '<div class="et_pb_text_7_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><h3>Contact Us</h3></div></div>',
    f'{menu_addition_de}<div class="et_pb_text_7_tb_header et_pb_text et_pb_bg_layout_light et_clickable et_pb_module et_flex_module menu-hover-animate"><div class="et_pb_text_inner"><h3>Kontakt</h3></div></div>'
)

# Update language switchers in DE header
de_head_and_header = re.sub(r'href="\.\./index\.html"', 'href="../land-acquisition.html"', de_head_and_header)
de_head_and_header = re.sub(r'href="\.\./fr/index\.html"', 'href="../fr/acquisition-de-terrains.html"', de_head_and_header)

de_footer_and_scripts = de_footer_and_scripts.replace(
    '<li><a href="contact-us.html">Contact Us</a></li>',
    '<li><a href="bauland-verkaufen.html" style="color:#2ea3f2;font-weight:600;">Bauland verkaufen</a></li><li><a href="contact-us.html">Kontakt</a></li>'
)

de_body_content = '''
<div id="et-main-area">
  <div id="main-content">
    <article class="page type-page status-publish hentry">
      
      <!-- HERO SECTION -->
      <section class="sp-land-hero">
        <div class="sp-land-hero-inner">
          <span class="sp-badge">Silverpine Capital &bull; Baulandankauf</span>
          <h1>Verkaufen Sie Ihr Bauland direkt an einen Schweizer Projektentwickler</h1>
          <p>Wir erwerben Baugrundstücke, entwicklungsfähige Parzellen und Abbruchobjekte im Kanton Waadt (Bezirk Nyon, La Côte, Genfersee) und in der Zentralschweiz (Nidwalden, Luzern). 100% diskret, provisionsfrei und mit raschem Entscheid durch Schweizer Familienkapital.</p>
          <div class="sp-hero-cta-group">
            <a href="#evaluation-form" class="sp-btn-gold"><i class="fas fa-file-invoice"></i> Unverbindliche Grundstücksbewertung anfordern</a>
            <a href="#acquisition-criteria" class="sp-btn-outline-light">Unser Ankaufsprofil</a>
          </div>
        </div>
      </section>

      <!-- TWO-COLUMN PHILOSOPHY -->
      <section class="sp-land-intro-section">
        <div class="container sp-intro-grid">
          <div class="sp-intro-text">
            <span class="text-subtitle">Direktankauf &bull; Ohne Maklergebühren</span>
            <h2>Ein verlässlicher Partner mit generationenübergreifender Perspektive</h2>
            <p>Der Verkauf von Bauland oder einer Liegenschaft mit Ausbaupotenzial ist eine wichtige Weichenstellung. Anders als traditionelle Makler vermitteln wir nicht, sondern <strong>treten direkt als solventer Käufer und Projektentwickler auf</strong>.</p>
            <p>Silverpine wurde von der Familie Meister in Nidwalden gegründet und realisiert anspruchsvolle Wohnbauten am Genfersee und in der Zentralschweiz. Mit unabhängigem Eigenkapital bieten wir Ihnen kurze Entscheidungswege, flexible Vertragsmodelle (Kauf gegen Barzahlung, Realabtausch oder Co-Development) und höchste Diskretion.</p>
          </div>
          <div class="sp-quote-card">
            <p>"Unser Kapital ist geduldig, unsere Perspektive generationenübergreifend und unser Anspruch kompromisslos: Wir schaffen bleibende Werte, die über Jahrzehnte Bestand haben."</p>
            <div class="sp-author">Stefan Meister</div>
            <div class="sp-role">Gründer &amp; Präsident, Silverpine AG</div>
            <div style="margin-top: 20px; display: flex; gap: 18px; border-top: 1px solid #e0e0e0; padding-top: 15px; font-size: 0.88rem; color: #666;">
              <div><strong style="color: #1a1a1a;">0%</strong> Maklerprovision</div>
              <div>&bull;</div>
              <div><strong style="color: #1a1a1a;">5-7 Tage</strong> Machbarkeitsprüfung</div>
              <div>&bull;</div>
              <div><strong style="color: #1a1a1a;">100%</strong> Diskretion</div>
            </div>
          </div>
        </div>
      </section>

      <!-- 4 ADVANTAGE PILLARS -->
      <section class="sp-advantages-section">
        <div class="container">
          <div class="sp-section-header">
            <span class="text-subtitle">Ihre Vorteile beim Verkauf an Silverpine</span>
            <h2>Warum Grundeigentümer direkt mit uns zusammenarbeiten</h2>
            <p>Direkte Kommunikation, transparente Wertermittlung und massgeschneiderte Transaktionsstrukturen ohne Reibungsverluste.</p>
          </div>

          <div class="sp-pillars-grid">
            <div class="sp-pillar-card">
              <div class="sp-pillar-icon"><i class="fas fa-user-shield"></i></div>
              <h3>Absolute Diskretion</h3>
              <p>Keine öffentlichen Inserate, keine störenden Verkaufsschilder, kein Nachbarschaftsgelände. Auf Wunsch unterzeichnen wir vorab eine Vertraulichkeitsvereinbarung (NDA).</p>
            </div>

            <div class="sp-pillar-card">
              <div class="sp-pillar-icon"><i class="fas fa-chart-line"></i></div>
              <h3>Fundierte Wertermittlung</h3>
              <p>Unsere Architekten und Projektentwickler analysieren Ausnützungsziffern (ÜNZ/IBUS) und Bauzonenordnungen nach der Residualwertmethode, um Ihnen ein marktgerechtes Kaufangebot zu unterbreiten.</p>
            </div>

            <div class="sp-pillar-card">
              <div class="sp-pillar-icon"><i class="fas fa-handshake"></i></div>
              <h3>Flexible Vertragsmodelle</h3>
              <p>Kauf mit sofortiger Barzahlung, Beteiligung am Projekterfolg im Rahmen eines Joint-Ventures oder Realabtausch gegen eine schlüsselfertige Luxusvilla im Neubauprojekt.</p>
            </div>

            <div class="sp-pillar-card">
              <div class="sp-pillar-icon"><i class="fas fa-coins"></i></div>
              <h3>Eigenfinanziertes Schweizer Kapital</h3>
              <p>Dank solidem Eigenkapital sind wir unabhängig von schwerfälligen Bankkommissionen. Wir entscheiden verbindlich, professionell und ohne Verzögerung.</p>
            </div>
          </div>
        </div>
      </section>

      <!-- CRITERIA SECTION -->
      <section class="sp-criteria-section" id="acquisition-criteria">
        <div class="container">
          <div class="sp-section-header">
            <span class="text-subtitle">Suchprofil &bull; Schweizer Immobilienmarkt</span>
            <h2>Unser Ankaufsprofil für Grundstücke</h2>
            <p>Silverpine prüft kontinuierlich Liegenschaften und Parzellen mit folgendem Profil:</p>
          </div>

          <div class="sp-criteria-grid">
            <div class="sp-criteria-box">
              <h3><i class="fas fa-map-marker-alt" style="color:#2ea3f2;"></i> Bevorzugte Regionen &amp; Gemeinden</h3>
              <ul class="sp-criteria-list">
                <li><i class="fas fa-check"></i> <div><strong>Kanton Waadt (Bezirk Nyon &amp; La Côte):</strong> Nyon, Trélex, Givrins, Tannay, Founex, Coppet, Commugny, Mies, Crans-près-Céligny, Saint-Prex, Morges, Rolle, Aubonne, Saint-Cergue.</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Kanton Genf:</strong> Rive Droite, Rive Gauche und Gemeinden an der Grenze zur Terre Sainte.</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Zentralschweiz (Vierwaldstättersee):</strong> Kanton Nidwalden (Ennetbürgen, Hergiswil, Stans, Buochs) sowie ausgewählte Lagen im Kanton Luzern.</div></li>
              </ul>
            </div>

            <div class="sp-criteria-box">
              <h3><i class="fas fa-vector-square" style="color:#2ea3f2;"></i> Grundstücks- &amp; Objekttypen</h3>
              <ul class="sp-criteria-list">
                <li><i class="fas fa-check"></i> <div><strong>Unbebautes Bauland:</strong> Ab 800 m² bis über 25'000 m² in Wohnzonen (Villen, niedrige oder mittlere Dichte).</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Bestandesliegenschaften auf grossen Parzellen:</strong> Einfamilienhäuser mit grosszügigem Umschwung und Potenzial für Parzellenteilung oder Verdichtung.</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Abbruch- &amp; Sanierungsobjekte:</strong> Veraltete Wohnbauten oder Areale mit Potenzial für hochwertigen Neubau.</div></li>
                <li><i class="fas fa-check"></i> <div><strong>Areale mit Quartierplanpflicht:</strong> Grundstücke im Rahmen anstehender kommunaler Zonenplanrevisionen.</div></li>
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
              <span class="sp-badge">Vertrauliche Anfrage</span>
              <h2>Unverbindliche Grundstücksbewertung anfordern</h2>
              <p>Geben Sie uns die Eckdaten Ihres Grundstücks bekannt. Stefan Meister und unser Akquisitionsteam prüfen die Parzelle diskret und melden sich innerhalb von 3 bis 5 Werktagen bei Ihnen.</p>
            </div>

            <form class="sp-land-form" action="../contact-us.html" method="POST">
              <div class="sp-form-group">
                <label for="first_name">Vorname *</label>
                <input type="text" id="first_name" name="first_name" placeholder="z.B. Markus" required />
              </div>
              <div class="sp-form-group">
                <label for="last_name">Nachname *</label>
                <input type="text" id="last_name" name="last_name" placeholder="z.B. Keller" required />
              </div>
              <div class="sp-form-group">
                <label for="email">E-Mail-Adresse *</label>
                <input type="email" id="email" name="email" placeholder="z.B. m.keller@bluewin.ch" required />
              </div>
              <div class="sp-form-group">
                <label for="phone">Telefonnummer *</label>
                <input type="tel" id="phone" name="phone" placeholder="z.B. +41 79 123 45 67" required />
              </div>
              <div class="sp-form-group">
                <label for="location">Kanton &amp; Gemeinde *</label>
                <input type="text" id="location" name="location" placeholder="z.B. Trélex (VD), Nyon (VD), Ennetbürgen (NW)" required />
              </div>
              <div class="sp-form-group">
                <label for="parcel_no">Parzellennummer (Optional)</label>
                <input type="text" id="parcel_no" name="parcel_no" placeholder="z.B. Parzelle Nr. 1284" />
              </div>
              <div class="sp-form-group">
                <label for="surface">Ungefähre Grundstücksfläche (m²)</label>
                <input type="number" id="surface" name="surface" placeholder="z.B. 1600" />
              </div>
              <div class="sp-form-group">
                <label for="property_type">Aktueller Zustand der Liegenschaft</label>
                <select id="property_type" name="property_type">
                  <option value="bare_land">Unbebautes Baugrundstück</option>
                  <option value="existing_house">Bestehendes Haus mit grossem Umschwung (Teilungspotenzial)</option>
                  <option value="teardown">Abbruchliegenschaft / sanierungsbedürftig</option>
                  <option value="agricultural_potential">Landwirtschaftliche Fläche mit Einzonungsperspektive</option>
                  <option value="other">Sonstige Ausgangslage</option>
                </select>
              </div>
              <div class="sp-form-group sp-form-full">
                <label for="deal_preference">Bevorzugtes Verkaufsmodell</label>
                <select id="deal_preference" name="deal_preference">
                  <option value="direct_sale">Direktverkauf gegen Barzahlung</option>
                  <option value="joint_venture">Joint-Venture / Erfolgsbeteiligung am Projekt</option>
                  <option value="property_exchange">Realabtausch (Tausch gegen schlüsselfertige Villa im Neubau)</option>
                  <option value="advice_needed">Offen für Beratung &amp; Machbarkeitsanalyse</option>
                </select>
              </div>
              <div class="sp-form-group sp-form-full">
                <label for="notes">Zusätzliche Angaben / Bemerkungen</label>
                <textarea id="notes" name="notes" rows="4" placeholder="Wichtige Hinweise wie Dienstbarkeiten, gewünschter Zeithorizont..."></textarea>
              </div>
              <div class="sp-form-full sp-checkbox-group">
                <input type="checkbox" id="nda_consent" name="nda_consent" required checked />
                <label for="nda_consent" style="margin-bottom:0; text-transform:none; font-size:0.88rem; color:#b0b7c0;">
                  Ich wünsche eine vertrauliche, unverbindliche Ersteinschätzung unter Wahrung vollständiger Diskretion.
                </label>
              </div>
              <div class="sp-form-actions">
                <button type="submit" class="sp-btn-submit-land"><i class="fas fa-paper-plane" style="margin-right:8px;"></i> Vertrauliche Bewertung anfordern</button>
              </div>
            </form>

            <div class="sp-form-guarantee">
              <p><i class="fas fa-lock" style="color:#2ea3f2; margin-right:6px;"></i> Direkter Kontakt mit Stefan Meister &bull; Bürgenstockstrasse 52, CH-6373 Ennetbürgen &bull; +41 79 395 49 58 &bull; sales@silverpine.ch</p>
            </div>
          </div>
        </div>
      </section>

      <!-- FAQ SECTION -->
      <section class="sp-faq-section">
        <div class="container">
          <div class="sp-section-header">
            <span class="text-subtitle">Häufig gestellte Fragen</span>
            <h2>Wissenswertes für Grundeigentümer</h2>
            <p>Antworten auf die wichtigsten Fragen beim Direktverkauf von Bauland an einen Schweizer Bauträger.</p>
          </div>

          <div class="sp-faq-container">
            <div class="sp-faq-item">
              <div class="sp-faq-question">Warum sollte ich direkt an Silverpine statt über einen Makler verkaufen?</div>
              <div class="sp-faq-answer">Beim Direktverkauf an Silverpine sparen Sie die übliche Maklerprovision von 3% bis 5% zzgl. MwSt. Zudem wahren wir absolute Diskretion ohne öffentliche Portalinserate oder Verkaufsschilder vor Ort. Sie verhandeln direkt mit den Entscheidungsträgern, was den Abschluss beschleunigt und Sicherheit gibt.</div>
            </div>

            <div class="sp-faq-item">
              <div class="sp-faq-question">Wie wird der Wert meines Baulands ermittelt?</div>
              <div class="sp-faq-answer">Wir wenden die in der Schweiz etablierte Residualwertmethode an. Unsere internen Architekten prüfen die realisierbare Geschossfläche gemäss Bau- und Zonenordnung (BZO/IBUS), die kalkulierten Baukosten sowie die erzielbaren Marktpreise für hochwertige Wohnresidenzen in der Gemeinde, um Ihnen ein faires Angebot zu unterbreiten.</div>
            </div>

            <div class="sp-faq-item">
              <div class="sp-faq-question">Kann ich bis zur Baubewilligung in meiner Liegenschaft wohnen bleiben?</div>
              <div class="sp-faq-answer">Ja, das ist gängige Praxis. Da das Bewilligungsverfahren im Kanton Waadt oder in der Zentralschweiz meist 12 bis 24 Monate in Anspruch nimmt, vereinbaren wir regelmässig gestaffelte Eigentumsübertragungen oder unentgeltliche Wohnrechte bis zum Baustart.</div>
            </div>

            <div class="sp-faq-item">
              <div class="sp-faq-question">Ist ein Abtausch gegen eine Neubauvilla im Projekt möglich?</div>
              <div class="sp-faq-answer">Ja, der Realabtausch ist ein beliebtes Modell. Sie können den Gegenwert Ihres Baulands ganz oder teilweise gegen eine hochwertige, schlüsselfertige Villa im neu entstehenden Wohnprojekt eintauschen – häufig verbunden mit steuerlichen Vorteilen bei der Grundstückgewinnsteuer.</div>
            </div>

            <div class="sp-faq-item">
              <div class="sp-faq-question">Wie wird bei Erbengemeinschaften oder komplexen Besitzverhältnissen vorgegangen?</div>
              <div class="sp-faq-answer">Wir arbeiten regelmässig mit Erbengemeinschaften, Notaren und Treuhändern zusammen. Wir unterstützen bei Grenzbereinigungen und strukturieren Lösungen, die allen Beteiligten eine zeitnahe, faire Auszahlung ermöglichen.</div>
            </div>
          </div>
        </div>
      </section>

    </article>
  </div>
</div>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebPage",
      "@id": "https://silverpine.ch/de/bauland-verkaufen.html#webpage",
      "url": "https://silverpine.ch/de/bauland-verkaufen.html",
      "name": "Bauland verkaufen Schweiz | Baulandankauf & Projektentwicklung | Silverpine",
      "description": "Silverpine kauft Bauland, entwicklungsfähige Grundstücke und Abbruchobjekte im Kanton Waadt (Nyon, Genfersee) und der Zentralschweiz.",
      "inLanguage": "de-CH"
    },
    {
      "@type": "Service",
      "name": "Baulandankauf & Immobilienentwicklung",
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
          {"@type": "AdministrativeArea", "name": "Kanton Waadt"},
          {"@type": "AdministrativeArea", "name": "Bezirk Nyon"},
          {"@type": "AdministrativeArea", "name": "Kanton Nidwalden"},
          {"@type": "AdministrativeArea", "name": "Zentralschweiz"}
        ]
      }
    }
  ]
}
</script>
'''

full_de_page = de_head_and_header + de_body_content + de_footer_and_scripts

with open(os.path.join(BASE_DIR, "de", "bauland-verkaufen.html"), "w", encoding="utf-8") as f:
    f.write(full_de_page)

print("Created de/bauland-verkaufen.html successfully!")

