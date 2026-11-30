import re
import os
import shutil

source_file = "/Users/eliainnamorati/Desktop/silverpine website/lenval_projects_raw.html"
target_file = "/Users/eliainnamorati/Desktop/silverpine website/projects.html"
projects_copy = "/Users/eliainnamorati/Desktop/silverpine website/lenval-projects.html"

with open(source_file, "r", encoding="utf-8") as f:
    html = f.read()

# 1. Prepare Silverpine SVG
with open('/Users/eliainnamorati/Desktop/silverpine website/S_silverpine-logo.svg', 'r', encoding='utf-8') as f:
    raw_svg = f.read()

clean_svg = re.sub(r'<\?xml[^>]*\?>', '', raw_svg).strip()
clean_svg = re.sub(r'<svg[^>]*>', '<svg width="100%" height="100%" viewBox="0 0 350 60" fill="currentColor" xmlns="http://www.w3.org/2000/svg">', clean_svg)
clean_svg = clean_svg.replace('fill: #fff;', 'fill: currentColor;')
clean_svg = clean_svg.replace('fill="#fff"', 'fill="currentColor"')
clean_svg = clean_svg.replace('fill="#ffffff"', 'fill="currentColor"')

out = html

# 2. Replace Logos with safe whitespace-tolerant regex
# Preloader Logo
out = re.sub(
    r'(<div data-prevent-flicker="" data-preloader-logo="" data-el="ctn" class="new-preloader_logo_c"><div class="logo w-embed">)\s*<svg.*?</svg>\s*(</div></div>)',
    lambda m: m.group(1) + clean_svg + m.group(2),
    out,
    count=1,
    flags=re.DOTALL
)

# Header Logo
out = re.sub(
    r'(<a data-header-logo="" aria-label=")[^"]*(" href="[^"]*" class="logo_lenval w-inline-block"><div class="logo w-embed">)\s*<svg.*?</svg>\s*(</div></a>)',
    lambda m: m.group(1) + "Silverpine Group AG" + m.group(2) + clean_svg + m.group(3),
    out,
    count=1,
    flags=re.DOTALL
)

# Footer Desktop Logo
out = re.sub(
    r'(<div data-fluid-mask="" class="logo lenval b-desk w-embed">)\s*<svg.*?</svg>\s*(</div>)',
    lambda m: m.group(1) + clean_svg + m.group(2),
    out,
    count=1,
    flags=re.DOTALL
)

# Footer Mobile Logo
out = re.sub(
    r'(<div class="logo lenval b-mob w-embed">)\s*<svg.*?</svg>\s*(</div>)',
    lambda m: m.group(1) + clean_svg + m.group(2),
    out,
    count=1,
    flags=re.DOTALL
)

# 3. Replace Head Metadata, Typekit (Ivy Mode), and Stylesheets
head_meta_regex = re.search(r'<title>.*?</title>.*?<meta content="width=device-width, initial-scale=1" name="viewport"/>', out, re.DOTALL)
new_meta = '''<title>Projects — Silverpine Group AG | Creators of Refined Living &amp; Iconic Swiss Spaces</title>
<meta name="description" content="Explore Silverpine’s portfolio of iconic Swiss residential developments, from private waterfront estates on Lake Geneva to contemporary alpine residences in Central Switzerland."/>

<!-- Open Graph / Facebook / WhatsApp / iMessage / LinkedIn -->
<meta property="og:type" content="website"/>
<meta property="og:url" content="https://eliainnamorati-a11y.github.io/silverpine-v2-website/projects.html"/>
<meta property="og:site_name" content="Silverpine Group AG"/>
<meta property="og:title" content="Projects — Silverpine Group AG | Creators of Refined Living &amp; Iconic Swiss Spaces"/>
<meta property="og:description" content="Explore Silverpine’s portfolio of iconic Swiss residential developments, from private waterfront estates on Lake Geneva to contemporary alpine residences in Central Switzerland."/>
<meta property="og:image" content="https://eliainnamorati-a11y.github.io/silverpine-v2-website/assets/images/silverpine-open-graph.jpg"/>
<meta property="og:image:secure_url" content="https://eliainnamorati-a11y.github.io/silverpine-v2-website/assets/images/silverpine-open-graph.jpg"/>
<meta property="og:image:type" content="image/jpeg"/>
<meta property="og:image:width" content="1200"/>
<meta property="og:image:height" content="630"/>
<meta property="og:image:alt" content="Silverpine Group AG Architectural Projects"/>

<!-- Twitter / X -->
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:url" content="https://eliainnamorati-a11y.github.io/silverpine-v2-website/projects.html"/>
<meta name="twitter:title" content="Projects — Silverpine Group AG | Creators of Refined Living &amp; Iconic Swiss Spaces"/>
<meta name="twitter:description" content="Explore Silverpine’s portfolio of iconic Swiss residential developments, from private waterfront estates on Lake Geneva to contemporary alpine residences in Central Switzerland."/>
<meta name="twitter:image" content="https://eliainnamorati-a11y.github.io/silverpine-v2-website/assets/images/silverpine-open-graph.jpg"/>
<meta content="width=device-width, initial-scale=1" name="viewport"/>'''

if head_meta_regex:
    out = out[:head_meta_regex.start()] + new_meta + out[head_meta_regex.end():]
else:
    print("WARNING: head_meta_regex did not match in projects page!")

# Replace Webflow CSS link with local lenval.css, Typekit Ivy Mode, and lenis.css
out = re.sub(
    r'<link href="https://cdn\.prod\.website-files\.com/[^"]*?lenvalproperties\.webflow\.shared[^"]*?" rel="stylesheet"[^>]*?>',
    '''<link rel="stylesheet" href="https://use.typekit.net/ocw6jkq.css">
  <link rel="stylesheet" type="text/css" href="assets/css/lenval.css" />
  <link rel="stylesheet" type="text/css" href="assets/css/lenis.css" />
  <link rel="icon" type="image/jpeg" sizes="32x32" href="assets/images/cropped-silverpine-favicon-32x32.jpg" />
  <link rel="apple-touch-icon" sizes="180x180" href="assets/images/cropped-silverpine-favicon-180x180.jpg" />
  <style>
    @font-face {
      font-family: 'Ivy Mode';
      src: url('assets/fonts/ivymode.woff2') format('woff2');
      font-weight: 100 900;
      font-style: normal;
      font-display: swap;
    }
    @font-face {
      font-family: 'ivymode';
      src: url('assets/fonts/ivymode.woff2') format('woff2');
      font-weight: 100 900;
      font-style: normal;
      font-display: swap;
    }
    @font-face {
      font-family: 'Financier Display';
      src: url('assets/fonts/ivymode.woff2') format('woff2');
      font-weight: 100 900;
      font-style: normal;
      font-display: swap;
    }
    :root {
      --_fonts---font-display: "Ivy Mode", "ivymode", "IvyMode-Light", Didot, "Cinzel", serif !important;
      --_fonts---h1--line-height: 0.96 !important;
      --_fonts---h1--letter-spacing: -0.015em !important;
      --_global-colors---base-1000--100: #17181c !important;
      --_global-colors---brand-500--100: #131417 !important;
    }
    h1, h2, h3, h4, .h1, .h2, .h3, [data-scroll-reveal="h"], .projects-hero-s_title, .project-card_info .h2, .cta-s_title .h1 {
      font-family: "Ivy Mode", "ivymode", "IvyMode-Light", Didot, "Cinzel", serif !important;
    }
    .h1, h1 {
      line-height: 0.96 !important;
      letter-spacing: -0.015em !important;
      font-feature-settings: normal !important;
    }
    .projects-hero-s_title .h2 {
      font-family: "Ivy Mode", "ivymode", "IvyMode-Light", Didot, "Cinzel", serif !important;
      font-size: clamp(2.4rem, 4.5vw, 4.2rem) !important;
      line-height: 1.05 !important;
      letter-spacing: -0.015em !important;
      font-weight: 400 !important;
    }
    .project-card_info .h2 {
      font-family: "Ivy Mode", "ivymode", "IvyMode-Light", Didot, "Cinzel", serif !important;
      font-size: clamp(2.2rem, 4vw, 3.8rem) !important;
      line-height: 1.02 !important;
      letter-spacing: -0.015em !important;
    }
    .cta-s_title .h1 {
      font-family: "Ivy Mode", "ivymode", "IvyMode-Light", Didot, "Cinzel", serif !important;
      font-size: clamp(2.2rem, 4.2vw, 4rem) !important;
      line-height: 1.05 !important;
      letter-spacing: -0.015em !important;
    }
    .logo_lenval .logo {
      aspect-ratio: 350 / 60 !important;
    }
    .footer-s_logo .logo {
      aspect-ratio: 350 / 60 !important;
      width: 100% !important;
      height: auto !important;
    }
    .footer-s_logo .logo svg {
      color: rgba(255, 255, 255, 0.08) !important;
      fill: currentColor !important;
      display: block !important;
      width: 100% !important;
      height: auto !important;
      transition: color 0.4s ease;
    }
    .footer-s_logo .logo:hover svg {
      color: rgba(255, 255, 255, 0.18) !important;
    }
    [data-current-time] {
      font-variant-numeric: tabular-nums;
    }
    /* Ensure Header remains completely floating & transparent */
    .header,
    .header_c,
    .transition-container > .theme_on-color {
      background-color: transparent !important;
      background: transparent !important;
    }
    /* Apply Silverpine signature charcoal grey exclusively to dark section backgrounds */
    .section.theme_on-dark,
    .section.theme_on-color,
    .footer.theme_on-dark,
    .cookies_card.theme_on-dark,
    .modal_menu.theme_on-dark,
    .new-preloader,
    .master-preloader {
      background-color: #17181c !important;
    }
  </style>''',
    out
)

# Clean out unpkg lenis link since we have local lenis.css
out = re.sub(r'<link rel="stylesheet" href="https://unpkg\.com/lenis[^"]*?" />\s*', '', out)

# Clean out old CDN preconnect and favicon links
out = re.sub(r'<link href="https://cdn\.prod\.website-files\.com"[^>]*?>\s*', '', out)
out = re.sub(r'<link href="https://cdn\.prod\.website-files\.com/69e0bb41d2ab22009f0e60c1/6a5cea28[^"]*?"[^>]*?>\s*', '', out)

# 4. Map all CDN media to local paths
out = out.replace("https://cdn.prod.website-files.com/69e0bb41d2ab22009f0e60c1/", "assets/images/lenval/")
out = out.replace("https://cdn.prod.website-files.com/69e15aa1d45aa73e62a536a8/", "assets/images/lenval/")
out = out.replace("https://pub-4c2c1f81870544708aa5a84832afaf3d.r2.dev/shadows/", "assets/video/")
out = out.replace("https://assets.lenvalproperties.com/projects/", "assets/video/")

# Replace dark brown hex in gradients
out = re.sub(r'#211a19', '#17181c', out, flags=re.IGNORECASE)
out = re.sub(r'#26100d', '#131417', out, flags=re.IGNORECASE)

# 5. Header Navigation & Swiss Clock
old_header_nav = '<nav class="header_nav"><a hover-nav-item="" href="/about" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">About us</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">About us</div></div></div></a><a hover-nav-item="" href="/projects" aria-current="page" class="nav-item w-inline-block w--current"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Projects</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Projects</div></div></div></a><a hover-nav-item="" href="/contact" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Contact</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Contact</div></div></div></a></nav>'

new_header_nav = '<nav class="header_nav"><a hover-nav-item="" href="index.html" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Home</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Home</div></div></div></a><a hover-nav-item="" href="about.html" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">About us</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">About us</div></div></div></a><a hover-nav-item="" href="projects.html" aria-current="page" class="nav-item w-inline-block w--current"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Projects</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Projects</div></div></div></a><a style="pointer-events: none; opacity: 0.55; cursor: default;" hover-nav-item="" href="javascript:void(0)" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Land Acquisition</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Land Acquisition</div></div></div></a><a style="pointer-events: none; opacity: 0.55; cursor: default;" hover-nav-item="" href="javascript:void(0)" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Contact</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Contact</div></div></div></a></nav>'

if old_header_nav in out:
    out = out.replace(old_header_nav, new_header_nav)
else:
    # regex fallback
    out = re.sub(r'<nav class="header_nav">.*?</nav>', new_header_nav, out, count=1, flags=re.DOTALL)

# Header Logo href -> index.html
out = re.sub(
    r'(<a data-header-logo="" [^>]*?href=")[^"]*(")',
    r'\1index.html\2',
    out,
    count=1
)

# Clock label
out = out.replace(
    '<div class="l1-list"><div data-current-time="" class="l1 text-dark">00:00</div><div class="l1 text-dark">UAE</div></div>',
    '<div class="l1-list"><div data-current-time="" class="l1 text-dark">00:00</div><div class="l1 text-dark">CH</div></div>'
)

# Mobile Menu Modal Links
old_mob_menu_regex = re.search(r'<div data-modal="list" class="modal_menu_list">.*?</div>\s*</div>\s*</div>', out, re.DOTALL)
new_mob_menu = '''<div data-modal="list" class="modal_menu_list"><a aria-label="Home" hover-link="" data-modal-close="mob" href="index.html" class="link w-inline-block"><div class="link_label"><div class="h2">Home</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><div class="modal_menu_divider"></div><a aria-label="About us" hover-link="" data-modal-close="mob" href="about.html" class="link w-inline-block"><div class="link_label"><div class="h2">About us</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><div class="modal_menu_divider"></div><a aria-label="Projects" hover-link="" data-modal-close="mob" href="projects.html" aria-current="page" class="link w-inline-block w--current"><div class="link_label"><div class="h2">Projects</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><div class="modal_menu_divider"></div><a style="pointer-events: none; opacity: 0.55; cursor: default;" aria-label="Land Acquisition" hover-link="" data-modal-close="mob" href="javascript:void(0)" class="link w-inline-block"><div class="link_label"><div class="h2">Land Acquisition</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><div class="modal_menu_divider"></div><a style="pointer-events: none; opacity: 0.55; cursor: default;" aria-label="Contact" hover-link="" data-modal-close="mob" href="javascript:void(0)" class="link w-inline-block"><div class="link_label"><div class="h2">Contact</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a></div>'''

out = re.sub(r'<div data-modal="list" class="modal_menu_list">.*?</div>(?=\s*</div>\s*</div>\s*<div class="modal_b">)', new_mob_menu, out, count=1, flags=re.DOTALL)

# 6. Preloader Text & Real Image
out = out.replace(
    '<div data-prevent-flicker="" data-el="p" class="l1 text-dark">Lenval Properties</div><div data-prevent-flicker="" data-el="p" class="h3 s text-dark">Boutique Developer of Private Residences</div>',
    '<div data-prevent-flicker="" data-el="p" class="l1 text-dark">Silverpine Group AG</div><div data-prevent-flicker="" data-el="p" class="h3 s text-dark">Boutique Developer of Iconic Swiss Residences</div>'
)
out = out.replace(
    'Lenval uses cookies to deliver a considered browsing experience.',
    'Silverpine uses essential cookies to deliver a considered browsing experience.'
)

# Preloader Image -> Domaine de Bellevue
out = re.sub(
    r'<img loading="eager" src="assets/images/lenval/6a6f537b8860947ad7bbfc1f_project-j-3\.webp"[^>]*?class="img"/>',
    '<img loading="eager" src="assets/images/Domaine-de-Bellevue-Project.webp" alt="Domaine de Bellevue" sizes="100vw" srcset="assets/images/Domaine-de-Bellevue-Project-480x270.webp 480w, assets/images/Domaine-de-Bellevue-Project-980x551.webp 980w, assets/images/Domaine-de-Bellevue-Project-1280x720.webp 1280w, assets/images/Domaine-de-Bellevue-Project.webp 1920w" class="img"/>',
    out
)

# 7. Hero Section
out = out.replace(
    'Boutique developments built with intention and designed to endure',
    'Boutique Swiss developments crafted with intention, natural stone, and generational permanence'
)
out = out.replace(
    'A Waterfront Residence Defined by Privacy.',
    'Lakeside Sanctuaries &amp; Alpine Residences Defined by Privacy.'
)

# Hero shadow video & poster
out = out.replace(
    'poster="assets/images/lenval/6a01267b2163cef7bb84d342_shadow_projects_01.webp"',
    'poster="assets/images/shadow_projects_01.webp"'
)
out = out.replace(
    'src="assets/video/shadow_projects_export.webm"',
    'src="assets/video/shadow_projects_export.webm"'
)

# 8. Project Cards Stack (Authentic Swiss Projects)

# Card 1: Project S -> Domaine de Bellevue
out = out.replace(
    'aria-label="Project S" href="/projects/project-s"',
    'aria-label="Domaine de Bellevue" href="domaine-de-bellevue.html"'
)
out = re.sub(
    r'<img data-parallax-img-in="" data-parallax-img-out="" alt="" src="assets/images/lenval/6a7782f206fed1a5421f33b9_project-s-7\.webp"[^>]*?class="img-p-s"/>',
    '<img data-parallax-img-in="" data-parallax-img-out="" alt="Domaine de Bellevue" src="assets/images/Domaine-de-Bellevue-Project.webp" loading="eager" sizes="100vw" srcset="assets/images/Domaine-de-Bellevue-Project-480x270.webp 480w, assets/images/Domaine-de-Bellevue-Project-980x551.webp 980w, assets/images/Domaine-de-Bellevue-Project-1280x720.webp 1280w, assets/images/Domaine-de-Bellevue-Project.webp 1920w" class="img-p-s"/>',
    out
)
out = out.replace(
    '<div class="data-list"><p data-scroll-reveal="p" class="l1 text-dark">Jubail Island, Abu Dhabi</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">Project S</h3>',
    '<div class="data-list"><p data-scroll-reveal="p" class="l1 text-dark">District of Nyon, Vaud</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">Domaine de Bellevue</h3>'
)

# Card 2: Project J -> Villas du Vallon
out = out.replace(
    'aria-label="Project J" href="/projects/project-j"',
    'aria-label="Villas du Vallon" href="villas-de-vallon.html"'
)
out = re.sub(
    r'<img data-parallax-img-in="" data-parallax-img-out="" alt="" src="assets/images/lenval/6a6f7ebe9b897dc237a9b051_project-j-5\.webp"[^>]*?class="img-p-s"/>',
    '<img data-parallax-img-in="" data-parallax-img-out="" alt="Villas du Vallon" src="assets/images/Villas-de-Vallon-project.webp" loading="eager" sizes="100vw" srcset="assets/images/Villas-de-Vallon-project-480x270.webp 480w, assets/images/Villas-de-Vallon-project-980x551.webp 980w, assets/images/Villas-de-Vallon-project-1280x720.webp 1280w, assets/images/Villas-de-Vallon-project.webp 1920w" class="img-p-s"/>',
    out
)
out = out.replace(
    '<div class="data-list"><p data-scroll-reveal="p" class="l1 text-dark">Jubail Island, Abu Dhabi</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">Project J</h3>',
    '<div class="data-list"><p data-scroll-reveal="p" class="l1 text-dark">Commugny, Canton de Vaud</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">Villas du Vallon</h3>'
)

# Card 3: The Den -> Bürgenstock Crest
out = out.replace(
    'aria-label="The Den" href="/projects/the-den"',
    'aria-label="Bürgenstock Crest" href="contact-us.html"'
)
out = re.sub(
    r'<img data-parallax-img-in="" data-parallax-img-out="" alt="" src="assets/images/lenval/6a778aab1f6681ee558e6866_the-den-13\.webp"[^>]*?class="img-p-s"/>',
    '<img data-parallax-img-in="" data-parallax-img-out="" alt="Bürgenstock Crest" src="assets/images/image05_sejour-2_final_cropped_processed_by_imagy-1-scaled.webp" loading="eager" sizes="100vw" class="img-p-s"/>',
    out
)
out = out.replace(
    '<div class="data-list"><p data-scroll-reveal="p" class="l1 text-dark">Palm Jumeirah, Dubai</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">The Den</h3>',
    '<div class="data-list"><p data-scroll-reveal="p" class="l1 text-dark">Lake Lucerne, Ennetbürgen</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">Bürgenstock Crest</h3>'
)

# Card 4: Project G -> Résidence du Lac
out = re.sub(
    r'<img data-parallax-img-in="" data-parallax-img-out="" alt="" src="assets/images/lenval/69f7d29f3fc5f681b08f23eb_img22%201\.webp"[^>]*?class="img-p-s"/>',
    '<img data-parallax-img-in="" data-parallax-img-out="" alt="Résidence du Lac" src="assets/images/domaine-project-view.webp" loading="eager" sizes="100vw" class="img-p-s"/>',
    out
)
out = out.replace(
    '<div class="data-list"><p data-scroll-reveal="p" class="l1 text-dark">Jubail Island, Abu Dhabi</p><div data-scroll-reveal="p" class="data-list_divider"></div><p data-scroll-reveal="p" class="l1 text-dark">Coming soon</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">Project G</h3>',
    '<div class="data-list"><p data-scroll-reveal="p" class="l1 text-dark">Lake Geneva, Canton de Vaud</p><div data-scroll-reveal="p" class="data-list_divider"></div><p data-scroll-reveal="p" class="l1 text-dark">Coming soon</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">Résidence du Lac</h3>'
)

# 9. CTA Section (Integrity)
out = out.replace(
    '“Every Lenval development begins and ends with the highest standards <br/>of integrity”',
    '“Every Silverpine development begins and ends with the highest standards <br/>of Swiss craft &amp; enduring integrity”'
)
out = out.replace(
    '“Every Lenval development begins and ends with the highest standards \nof integrity”',
    '“Every Silverpine development begins and ends with the highest standards <br/>of Swiss craft &amp; enduring integrity”'
)
out = out.replace(
    'Integrity is the foundation of every decision we make. From identifying opportunities and selecting partners to managing construction and delivering completed projects, we are guided by transparency and accountability.',
    'Integrity is the bedrock of every decision we make. Guided by Swiss architectural precision, discreet privacy, and uncompromising Minergie craftsmanship, we create properties designed to preserve capital and endure for generations.'
)

# CTA Background Image -> Outdoor Vallon
out = re.sub(
    r'<img data-parallax="img" loading="eager" alt="" src="assets/images/lenval/6a6f537ab0c3a22e9f1ca055_project-j-8\.webp"[^>]*?class="img-p-s"/>',
    '<img data-parallax="img" loading="eager" alt="Silverpine Swiss Architecture" src="assets/images/outdoor-vallon.webp" sizes="(max-width: 1920px) 100vw, 1920px" class="img-p-s"/>',
    out
)

# 10. COMPLETE, COMPREHENSIVE FOOTER WITH ALL WEBSITE LINKS
footer_main_regex = re.search(r'(<div class="footer-s_main">.*?<div data-scroll-reveal="ctn" class="footer-s_bot">.*?</div>\s*</div>\s*</div>)', out, re.DOTALL)

complete_footer = '''<div class="footer-s_main"><div class="grid"><div data-scroll-reveal="ctn" class="footer-s_nav-title b-desk"><div class="l1 text-dark">Explore</div></div><div data-scroll-reveal="ctn" class="footer-s_nav"><a aria-label="Home" hover-link="" href="index.html" class="link w-inline-block"><div class="link_label"><div class="h2">Home</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><a aria-label="About us" hover-link="" href="about.html" class="link w-inline-block"><div class="link_label"><div class="h2">About us</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><a aria-label="Our Projects" hover-link="" href="#hero" aria-current="page" class="link w-inline-block w--current"><div class="link_label"><div class="h2">Our Projects</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><a aria-label="Contact" hover-link="" href="javascript:void(0)" style="pointer-events: none; opacity: 0.55; cursor: default;" class="link w-inline-block"><div class="link_label"><div class="h2">Contact</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a></div><div class="footer-s_officess"><div class="grid _6-columns"><div data-scroll-reveal="ctn" class="footer-s_officess_item"><div class="l1 text-dark">Headquarters</div><div class="u-16"></div><div class="contact-list"><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">M.</div></div><div class="contact-list_item_name"><a hover-link="" href="mailto:info@silverpine.ch" class="link w-inline-block"><div class="link_label"><div class="h3">info@silverpine.ch</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a></div></div><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">P.</div></div><div class="contact-list_item_name"><a hover-link="" href="tel:+41793954958" class="link w-inline-block"><div class="link_label"><div class="h3">+41 79 395 49 58</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a></div></div><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">A.</div></div><div class="contact-list_item_name"><div class="h3 text-dark">Bürgenstockstrasse 52<br/>CH-6373 Ennetbürgen</div></div></div><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">S.</div></div><div class="contact-list_item_name"><div class="h3 text-dark">Switzerland</div></div></div></div><div class="u-48"></div></div><div data-scroll-reveal="ctn" class="footer-s_officess_item"><div class="l1 text-dark">Regions &amp; Social</div><div class="u-16"></div><div class="contact-list"><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">R.</div></div><div class="contact-list_item_name"><div class="h3 text-dark">Lake Geneva &amp; La Côte<br/>District de Nyon, Vaud</div></div></div><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">C.</div></div><div class="contact-list_item_name"><div class="h3 text-dark">Central Switzerland<br/>Nidwalden, Lucerne, Zug</div></div></div><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">F.</div></div><div class="contact-list_item_name"><div style="display:flex; gap:12px; align-items:center; flex-wrap:wrap;"><a hover-link="" href="https://www.linkedin.com/company/silverpine-real-estate/" target="_blank" rel="noopener" class="link w-inline-block"><div class="link_label"><div class="h3">LinkedIn</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><span class="text-dark" style="opacity:0.4;">•</span><a hover-link="" href="https://www.instagram.com/silverpine.group" target="_blank" rel="noopener" class="link w-inline-block"><div class="link_label"><div class="h3">Instagram</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a></div></div></div></div><div class="u-48"></div></div></div></div></div></div><div class="u-192"></div><div data-scroll-reveal="ctn" class="footer-s_bot"><div class="grid"><div class="footer-s_year"><div class="l1 text-dark">©<span data-year="" class="year">2026</span>.</div></div><div class="footer-s_copyright"><div class="l1 text-dark">Silverpine Group AG. All rights reserved</div></div><div class="footer-s_legal"><div class="u-16"></div><div class="legal-cms w-dyn-list"><div data-comma-list="" role="list" class="legal-cms_list w-dyn-items" style="display:flex; gap:16px; align-items:center;"><div role="listitem" class="legal-cms_list_item w-dyn-item"><a hover-nav-item="" href="privacy-policy.html" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Privacy Policy</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Privacy Policy</div></div></div></a></div><span class="l1 text-dark" style="opacity:0.3;">•</span><div role="listitem" class="legal-cms_list_item w-dyn-item"><a hover-nav-item="" href="terms-and-conditions.html" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Terms of Use</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Terms of Use</div></div></div></a></div></div></div></div><div class="footer-s_credits"><div class="l1 text-dark" style="opacity:0.65; text-align:right;">Switzerland • Geneva • Zurich • Zug • Ennetbürgen</div></div></div></div>'''

if footer_main_regex:
    out = out[:footer_main_regex.start()] + complete_footer + out[footer_main_regex.end():]
    print("Found and replaced complete footer successfully in projects page!")
else:
    print("WARNING: footer_main_regex did not match in projects page!")

# Replace all root href paths
out = out.replace('href="/projects/project-j"', 'href="villas-de-vallon.html"')
out = out.replace('href="/projects/project-s"', 'href="domaine-de-bellevue.html"')
out = out.replace('href="/projects/the-den"', 'href="projects.html"')
out = out.replace('href="/projects"', 'href="projects.html"')
out = out.replace('href="/about"', 'href="about.html"')
out = out.replace('href="/contact"', 'href="javascript:void(0)"')
out = out.replace('href="/"', 'href="index.html"')
out = out.replace('href="lenval-about.html"', 'href="about.html"')
out = out.replace('href="lenval-projects.html"', 'href="projects.html"')
out = out.replace('href="lenval-home.html"', 'href="index.html"')

# Clean metadata, domain & third party URLs
out = out.replace('data-wf-domain="lenvalproperties.com"', 'data-wf-domain="silverpine.ch"')
out = re.sub(r'<meta property="og:video"[^>]*?>', '', out)
out = re.sub(r'<meta property="og:video:secure_url"[^>]*?>', '', out)
out = re.sub(r'href="[^"]*TERMS_OF_USE_LENVAL\.pdf"', 'href="terms-and-conditions.html"', out)
out = re.sub(r'href="[^"]*PRIVACY_POLICY_LENVAL\.pdf"', 'href="privacy-policy.html"', out)
out = out.replace('https://assets.lenvalproperties.com/tftl-logo_white.json', '')
out = out.replace('utm_source=lenval', 'utm_source=silverpine')

# 11. Contact Modal text
out = out.replace(
    'For partnership discussions, media enquiries, or any matter related to our work — we welcome direct conversation. All enquiries are handled personally and in confidence.',
    'For land opportunities, investment discussions, or any matter related to our Swiss developments — we welcome direct conversation. All enquiries are handled personally and in absolute Swiss confidentiality.'
)

# Replace any lingering mentions in modal or footer
out = out.replace('info@lenvalgroup.com', 'info@silverpine.ch')
out = out.replace('Lenval group', 'Silverpine Group AG')
out = out.replace('Lenval Properties', 'Silverpine Group AG')
out = out.replace('Lenval team', 'Silverpine team')
out = out.replace('Lenval', 'Silverpine')

# 12. Clean JSON-LD Schema
out = re.sub(r'<script type="application/ld\+json">.*?</script>', '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "CollectionPage",
  "name": "Projects — Silverpine Group AG",
  "description": "Explore Silverpine’s portfolio of iconic Swiss residential developments, from private waterfront estates on Lake Geneva to contemporary alpine residences in Central Switzerland.",
  "url": "https://silverpine.ch/projects.html",
  "inLanguage": "en",
  "about": {
    "@type": "Organization",
    "name": "Silverpine Group AG",
    "description": "Boutique residential developments built with intention and designed to endure",
    "email": "info@silverpine.ch",
    "telephone": "+41793954958",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "Bürgenstockstrasse 52",
      "addressLocality": "Ennetbürgen",
      "postalCode": "6373",
      "addressCountry": "CH"
    }
  }
}
</script>''', out, flags=re.DOTALL)

# 13. Replace Bottom Scripts
old_scripts = re.search(r'<script src="https://d3e54v103j8qbb.*?</body>', out, re.DOTALL)
if old_scripts:
    new_scripts = '''<script src="assets/js/jquery.min.js"></script>
<script src="assets/js/webflow.min.js"></script>
<script src="assets/js/gsap.min.js"></script>
<script src="assets/js/ScrollTrigger.min.js"></script>
<script src="assets/js/SplitText.min.js"></script>
<script src="assets/js/CustomEase.min.js"></script>
<script src="assets/js/Flip.min.js"></script>
<script src="assets/js/lenis.min.js"></script>
<script src="assets/js/three.min.js"></script>
<script src="assets/js/swiper.min.js"></script>
<script src="assets/js/lottie.min.js"></script>
<script src="assets/js/ActiveFrame.js"></script>
<script src="assets/js/lenval_engine.js"></script>
<script>
  // Live Swiss CET Clock Updater (Zurich / Geneva time)
  (function updateSwissClock() {
    function tick() {
      const els = document.querySelectorAll('[data-current-time]');
      if (els.length) {
        const now = new Date();
        const swissStr = now.toLocaleTimeString('en-GB', {
          timeZone: 'Europe/Zurich',
          hour: '2-digit',
          minute: '2-digit',
          hour12: false
        });
        els.forEach(el => { el.textContent = swissStr; });
      }
    }
    tick();
    setInterval(tick, 1000);
  })();
</script>
</body>'''
    out = out[:old_scripts.start()] + new_scripts + out[old_scripts.end():]
    print("Replaced bottom scripts with local assets successfully!")

# 14. Write to target file
with open(target_file, "w", encoding="utf-8") as f:
    f.write(out)

print(f"Generated {target_file} successfully ({len(out)} bytes)")
