import re
import os

import shutil

source_file = "/Users/eliainnamorati/.gemini/antigravity/scratch/lenval_homepage.html"
target_file = "/Users/eliainnamorati/Desktop/silverpine website/index.html"
lenval_home_copy = "/Users/eliainnamorati/Desktop/silverpine website/lenval-home.html"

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
new_meta = '''<title>Silverpine Group AG — Creators of Refined Living &amp; Iconic Swiss Spaces</title>
<meta name="description" content="Boutique residential developments and discreet land acquisitions across Canton de Vaud, Lake Geneva, and Central Switzerland. Built with intention, designed to endure."/>

<!-- Open Graph / Facebook / WhatsApp / iMessage / LinkedIn -->
<meta property="og:type" content="website"/>
<meta property="og:url" content="https://eliainnamorati-a11y.github.io/silverpine-v2-website/"/>
<meta property="og:site_name" content="Silverpine Group AG"/>
<meta property="og:title" content="Silverpine Group AG — Creators of Refined Living &amp; Iconic Swiss Spaces"/>
<meta property="og:description" content="Boutique residential developments and discreet land acquisitions across Canton de Vaud, Lake Geneva, and Central Switzerland. Built with intention, designed to endure."/>
<meta property="og:image" content="https://eliainnamorati-a11y.github.io/silverpine-v2-website/assets/images/silverpine-open-graph.jpg"/>
<meta property="og:image:secure_url" content="https://eliainnamorati-a11y.github.io/silverpine-v2-website/assets/images/silverpine-open-graph.jpg"/>
<meta property="og:image:type" content="image/jpeg"/>
<meta property="og:image:width" content="1200"/>
<meta property="og:image:height" content="630"/>
<meta property="og:image:alt" content="Silverpine Group AG — Creators of Refined Living &amp; Iconic Swiss Spaces"/>

<!-- Twitter / X -->
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:url" content="https://eliainnamorati-a11y.github.io/silverpine-v2-website/"/>
<meta name="twitter:title" content="Silverpine Group AG — Creators of Refined Living &amp; Iconic Swiss Spaces"/>
<meta name="twitter:description" content="Boutique residential developments and discreet land acquisitions across Canton de Vaud, Lake Geneva, and Central Switzerland. Built with intention, designed to endure."/>
<meta name="twitter:image" content="https://eliainnamorati-a11y.github.io/silverpine-v2-website/assets/images/silverpine-open-graph.jpg"/>
<meta content="width=device-width, initial-scale=1" name="viewport"/>'''

if head_meta_regex:
    out = out[:head_meta_regex.start()] + new_meta + out[head_meta_regex.end():]
else:
    print("WARNING: head_meta_regex did not match in home page!")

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
      --_fonts---h1--line-height: 0.92 !important;
      --_fonts---h1--letter-spacing: -0.018em !important;
      --_global-colors---base-1000--100: #17181c !important;
      --_global-colors---brand-500--100: #131417 !important;
    }
    h1, h2, h3, h4, .h1, .h2, .h3, [data-scroll-reveal="h"], .hero-s_title, .purpose-s_title_line-1, .arch-s_title, .mission-s_title-l, .mission-s_title-r, .card-capsule_content .h3 {
      font-family: "Ivy Mode", "ivymode", "IvyMode-Light", Didot, "Cinzel", serif !important;
    }
    .h1, h1 {
      line-height: 0.92 !important;
      letter-spacing: -0.018em !important;
      font-feature-settings: normal !important;
    }
    /* Hero Title Spacing & Layout: compact luxury editorial tracking & line-height */
    @media (min-width: 992px) {
      .hero-s_title {
        grid-area: 1/6/2/12 !important;
        padding-right: 0 !important;
      }
    }
    .hero-s_title .h1 {
      line-height: 0.92 !important;
      letter-spacing: -0.018em !important;
      overflow: visible !important;
    }
    /* Headroom buffer for Ivy Mode ascenders so 'f' in Refined is never clipped, with 0 vertical gap */
    .split-line-mask {
      padding-top: 0.1em !important;
      margin-top: -0.1em !important;
      padding-bottom: 0 !important;
      margin-bottom: 0 !important;
      overflow: clip !important;
    }
    .split-line {
      padding: 0 !important;
      margin: 0 !important;
      overflow: visible !important;
    }
    /* Keep words naturally spaced without artificial horizontal inflation */
    .split-word {
      padding: 0 !important;
      margin: 0 !important;
      overflow: visible !important;
    }
    .logo_lenval, .logo.lenval, .new-preloader_logo_c .logo {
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
    /* Ensure Header remains completely floating & transparent - no dark block behind menu */
    .header,
    .header_c,
    .transition-container > .theme_on-color {
      background-color: transparent !important;
      background: transparent !important;
    }
    /* Hide Lenval's .af video scrub canvas so authentic project photos shine with parallax */
    .project-card_video-scrub-w {
      display: none !important;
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

# Clean out old CDN preconnect and favicon links
out = re.sub(r'<link href="https://cdn\.prod\.website-files\.com"[^>]*?>\s*', '', out)
out = re.sub(r'<link href="https://cdn\.prod\.website-files\.com/69e0bb41d2ab22009f0e60c1/6a5cea28[^"]*?"[^>]*?>\s*', '', out)

# 4. Map all CDN media to local paths
out = out.replace("https://cdn.prod.website-files.com/69e0bb41d2ab22009f0e60c1/", "assets/images/lenval/")
out = out.replace("https://cdn.prod.website-files.com/69e15aa1d45aa73e62a536a8/", "assets/images/lenval/")
out = out.replace("https://pub-4c2c1f81870544708aa5a84832afaf3d.r2.dev/shadows/", "assets/video/")
out = out.replace("https://assets.lenvalproperties.com/projects/project-j_src.mp4", "assets/video/project-j_src.mp4")
out = out.replace("https://assets.lenvalproperties.com/projects/", "assets/video/")

# Replace dark brown hex in gradients
out = re.sub(r'#211a19', '#17181c', out, flags=re.IGNORECASE)
out = re.sub(r'#26100d', '#131417', out, flags=re.IGNORECASE)

# 5. Header Navigation & Swiss Clock
old_header_nav = '<nav class="header_nav"><a hover-nav-item="" href="/about" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">About us</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">About us</div></div></div></a><a hover-nav-item="" href="/projects" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Projects</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Projects</div></div></div></a><a hover-nav-item="" href="/contact" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Contact</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Contact</div></div></div></a></nav>'

new_header_nav = '<nav class="header_nav"><a hover-nav-item="" href="about.html" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">About us</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">About us</div></div></div></a><a hover-nav-item="" href="projects.html" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Projects</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Projects</div></div></div></a><a style="pointer-events: none; opacity: 0.55; cursor: default;" hover-nav-item="" href="javascript:void(0)" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Land Acquisition</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Land Acquisition</div></div></div></a><a style="pointer-events: none; opacity: 0.55; cursor: default;" hover-nav-item="" href="javascript:void(0)" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Contact</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Contact</div></div></div></a></nav>'

out = out.replace(old_header_nav, new_header_nav)

# Clock label
out = out.replace(
    '<div class="l1-list"><div data-current-time="" class="l1 text-dark">00:00</div><div class="l1 text-dark">UAE</div></div>',
    '<div class="l1-list"><div data-current-time="" class="l1 text-dark">00:00</div><div class="l1 text-dark">CH</div></div>'
)

# Mobile Menu Modal Links
old_mob_menu = '<div data-modal="list" class="modal_menu_list"><a aria-label="Home" hover-link="" data-modal-close="mob" href="/" aria-current="page" class="link w-inline-block w--current"><div class="link_label"><div class="h2">Home</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><div class="modal_menu_divider"></div><a aria-label="About us" hover-link="" data-modal-close="mob" href="/about" class="link w-inline-block"><div class="link_label"><div class="h2">About us</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><div class="modal_menu_divider"></div><a aria-label="Projects" hover-link="" data-modal-close="mob" href="/projects" class="link w-inline-block"><div class="link_label"><div class="h2">Projects</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><div class="modal_menu_divider"></div><a aria-label="Contact" hover-link="" data-modal-close="mob" href="/contact" class="link w-inline-block"><div class="link_label"><div class="h2">Contact</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a></div>'

new_mob_menu = '<div data-modal="list" class="modal_menu_list"><a aria-label="Home" hover-link="" data-modal-close="mob" href="#hero" aria-current="page" class="link w-inline-block w--current"><div class="link_label"><div class="h2">Home</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><div class="modal_menu_divider"></div><a aria-label="About us" hover-link="" data-modal-close="mob" href="about.html" class="link w-inline-block"><div class="link_label"><div class="h2">About us</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><div class="modal_menu_divider"></div><a aria-label="Projects" hover-link="" data-modal-close="mob" href="projects.html" class="link w-inline-block"><div class="link_label"><div class="h2">Projects</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><div class="modal_menu_divider"></div><a style="pointer-events: none; opacity: 0.55; cursor: default;" aria-label="Land Acquisition" hover-link="" data-modal-close="mob" href="javascript:void(0)" class="link w-inline-block"><div class="link_label"><div class="h2">Land Acquisition</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><div class="modal_menu_divider"></div><a style="pointer-events: none; opacity: 0.55; cursor: default;" aria-label="Contact" hover-link="" data-modal-close="mob" href="javascript:void(0)" class="link w-inline-block"><div class="link_label"><div class="h2">Contact</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a></div>'

out = out.replace(old_mob_menu, new_mob_menu)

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
    '<img loading="eager" src="assets/images/Domaine-de-Bellevue-Project.webp" alt="Domaine de Bellevue" sizes="(max-width: 1920px) 100vw, 1920px" srcset="assets/images/Domaine-de-Bellevue-Project-480x270.webp 480w, assets/images/Domaine-de-Bellevue-Project-980x551.webp 980w, assets/images/Domaine-de-Bellevue-Project-1280x720.webp 1280w, assets/images/Domaine-de-Bellevue-Project.webp 1920w" class="img"/>',
    out
)

# 7. Section 1 (Hero) - Format title lines cleanly with tight architectural tracking
out = re.sub(
    r'<h1 data-prevent-flicker="" data-scroll-reveal="h" class="h1 text-dark">Creators of Refined Living &amp; Iconic Spaces</h1>',
    '<h1 data-prevent-flicker="" data-scroll-reveal="h" class="h1 text-dark">Creators of Refined<br/>Living &amp; Iconic<br/>Spaces</h1>',
    out
)
# Floating capsule in Hero
out = re.sub(
    r'<div data-hero-project="" class="hero-s_project b-desk"><a aria-label="Project J" href="/projects/project-j"[^>]*>.*?</a></div>',
    '<div data-hero-project="" class="hero-s_project b-desk"><a aria-label="Domaine de Bellevue" href="domaine-de-bellevue.html" class="card-capsule w-inline-block"><div class="card-capsule_c"><div class="card-capsule_ico"><div class="ico-16 text-dark"><div class="ico w-embed"><svg width="100%" height="100%" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M10.7811 7.33327L7.20515 3.75726L8.14795 2.81445L13.3334 7.99993L8.14795 13.1853L7.20515 12.2425L10.7811 8.6666H2.66675V7.33327H10.7811Z" fill="currentColor"/></svg></div></div></div><div class="card-capsule_content"><div class="h3 text-dark">Domaine de Bellevue</div><div class="l1 text-dark">District of Nyon, Vaud</div></div></div></a></div>',
    out,
    flags=re.DOTALL
)
# Hero Background Video & Image -> Domaine de Bellevue
out = out.replace('assets/video/project-j_src.mp4', 'assets/images/domaine-de-bellevue-project.mp4')
out = re.sub(
    r'<img src="assets/images/lenval/6a5d29004c8783adb443b469_image_2026-07-19_224344489\.webp"[^>]*?class="img"/>',
    '<img src="assets/images/Domaine-de-Bellevue-Project.webp" loading="eager" data-parallax="img" alt="Domaine de Bellevue" sizes="100vw" srcset="assets/images/Domaine-de-Bellevue-Project-480x270.webp 480w, assets/images/Domaine-de-Bellevue-Project-980x551.webp 980w, assets/images/Domaine-de-Bellevue-Project-1280x720.webp 1280w, assets/images/Domaine-de-Bellevue-Project.webp 1920w" class="img"/>',
    out
)

# 8. Section 2 (About)
out = out.replace(
    'Lenval develops timeless landmarks shaped by architecture, design and creative landscapes with a deep connection to its environment.',
    'Silverpine develops timeless landmarks shaped by Swiss architecture, design and alpine landscapes with a deep connection to their natural environment.'
)
out = out.replace(
    'To craft exceptional properties and refined experiences.',
    'To craft exceptional Swiss properties and refined architectural experiences.'
)
out = out.replace(
    'Lenval combines deep financial and investment expertise with a refined development vision to create landmark properties that endure. Guided by precision, integrity, and a respect for craftsmanship, each project is designed to harmonise with its environment and elevate everyday living.',
    'Silverpine combines Swiss financial precision and investment expertise with a refined architectural vision to create landmark properties that endure. Guided by discipline, discretion, and an uncompromising respect for Swiss craftsmanship, each development harmonises with its alpine or lakeside environment.'
)
out = out.replace(
    'Every development is approached with an uncompromising attention to detail and a commitment to creating enduring value. From concept through completion, we curate every element to deliver exceptional spaces that define timeless elegance and sophistication.',
    'Every development is approached with rigorous Swiss engineering and a commitment to generational value. From land acquisition through master-planned delivery, we curate leading Swiss architects, general contractors, and artisans to create residences of enduring distinction.'
)
out = out.replace(
    'While our foundations are in Abu Dhabi, our vision is global: to develop the world’s most sought-after spaces.',
    'While our foundations are in Canton de Vaud and Central Switzerland, our standards are uncompromising: developing Switzerland’s most refined living spaces.'
)
out = re.sub(
    r'<a aria-label="Learn more" href="/about" class="btn_link w-inline-block"></a>',
    '<a aria-label="Learn more" href="about.html" class="btn_link w-inline-block"></a>',
    out
)
# About Image -> Domaine de Bellevue lake scenic architecture
out = re.sub(
    r'<img src="assets/images/lenval/6a6f583c2c071c03352b3d5b_project-s-1\.webp"[^>]*?class="img"/>',
    '<img src="assets/images/Domaine-de-Bellevue-Project.webp" loading="eager" sizes="(max-width: 2560px) 100vw, 2560px" srcset="assets/images/Domaine-de-Bellevue-Project-480x270.webp 480w, assets/images/Domaine-de-Bellevue-Project-980x551.webp 980w, assets/images/Domaine-de-Bellevue-Project-1280x720.webp 1280w, assets/images/Domaine-de-Bellevue-Project.webp 1920w" alt="Domaine de Bellevue Swiss Architecture" class="img"/>',
    out
)

# 9. Section 3 (Mission)
out = out.replace(
    'To deliver a seamless alignment of investment intellect and high-design sophistication—controlling the development lifecycle from acquisition to execution, and building timeless landmarks that foster enduring generational value.',
    'To deliver a seamless alignment of Swiss investment intellect and high-design architectural sophistication—controlling the development lifecycle from land acquisition to final delivery, building timeless properties that foster enduring generational wealth.'
)
# Mission Image -> Villas du Vallon architecture
out = re.sub(
    r'<img loading="eager" src="assets/images/lenval/6a7f7f8d8121287c482aced6_project-s-9\.webp"[^>]*?class="img"/>',
    '<img loading="eager" src="assets/images/Villas-de-Vallon-project.webp" alt="Villas du Vallon Swiss Architecture" sizes="(max-width: 1920px) 100vw, 1920px" srcset="assets/images/Villas-de-Vallon-project-480x270.webp 480w, assets/images/Villas-de-Vallon-project-980x551.webp 980w, assets/images/Villas-de-Vallon-project-1280x720.webp 1280w, assets/images/Villas-de-Vallon-project.webp 1920w" class="img"/>',
    out
)

# 10. Section 4 (Projects)
# Project 1: Project S -> Domaine de Bellevue (Text, Link & Image)
out = re.sub(
    r'<p data-scroll-reveal="p" class="l1 text-dark">Jubail Island, Abu Dhabi</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">Project S</h3>',
    '<p data-scroll-reveal="p" class="l1 text-dark">District of Nyon, Vaud</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">Domaine de Bellevue</h3>',
    out
)
out = re.sub(
    r'<a floating-tip-trigger="view-project" aria-label="Project S" href="/projects/project-s" class="project-card_link w-inline-block"></a>',
    '<a floating-tip-trigger="view-project" aria-label="Domaine de Bellevue" href="domaine-de-bellevue.html" class="project-card_link w-inline-block"></a>',
    out
)
out = re.sub(
    r'<img data-parallax-img-in="" data-parallax-img-out="" alt="" src="[^"]*?project-s-7[^"]*?"[^>]*?class="img-p-s"/>',
    '<img data-parallax-img-in="" data-parallax-img-out="" alt="Domaine de Bellevue" src="assets/images/Domaine-de-Bellevue-Project.webp" loading="eager" sizes="100vw" srcset="assets/images/Domaine-de-Bellevue-Project-480x270.webp 480w, assets/images/Domaine-de-Bellevue-Project-980x551.webp 980w, assets/images/Domaine-de-Bellevue-Project-1280x720.webp 1280w, assets/images/Domaine-de-Bellevue-Project.webp 1920w" class="img-p-s"/>',
    out
)

# Project 2: Project J -> Villas du Vallon (Text, Link & Image)
out = re.sub(
    r'<p data-scroll-reveal="p" class="l1 text-dark">Jubail Island, Abu Dhabi</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">Project J</h3>',
    '<p data-scroll-reveal="p" class="l1 text-dark">Commugny, Canton de Vaud</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">Villas du Vallon</h3>',
    out
)
out = re.sub(
    r'<a floating-tip-trigger="view-project" aria-label="Project J" href="/projects/project-j" class="project-card_link w-inline-block"></a>',
    '<a floating-tip-trigger="view-project" aria-label="Villas du Vallon" href="villas-de-vallon.html" class="project-card_link w-inline-block"></a>',
    out
)
out = re.sub(
    r'<img data-parallax-img-in="" data-parallax-img-out="" alt="" src="[^"]*?project-j-5[^"]*?"[^>]*?class="img-p-s"/>',
    '<img data-parallax-img-in="" data-parallax-img-out="" alt="Villas du Vallon" src="assets/images/Villas-de-Vallon-project.webp" loading="eager" sizes="100vw" srcset="assets/images/Villas-de-Vallon-project-480x270.webp 480w, assets/images/Villas-de-Vallon-project-980x551.webp 980w, assets/images/Villas-de-Vallon-project-1280x720.webp 1280w, assets/images/Villas-de-Vallon-project.webp 1920w" class="img-p-s"/>',
    out
)

# Project 3: The Den -> Bürgenstock Crest
out = re.sub(
    r'<p data-scroll-reveal="p" class="l1 text-dark">Palm Jumeirah, Dubai</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">The Den</h3>',
    '<p data-scroll-reveal="p" class="l1 text-dark">Lake Lucerne, Ennetbürgen</p></div><div class="u-8"></div><h3 data-scroll-reveal="h" class="h2 text-dark">Bürgenstock Crest</h3>',
    out
)
out = re.sub(
    r'<a floating-tip-trigger="view-project" aria-label="The Den" href="/projects/the-den" class="project-card_link w-inline-block"></a>',
    '<a floating-tip-trigger="view-project" aria-label="Bürgenstock Crest" href="projects.html" class="project-card_link w-inline-block"></a>',
    out
)

# Project Card Badges in Hero (Domaine de Bellevue)
out = out.replace(
    '<div data-prevent-flicker="" data-scroll-reveal="p" class="l1 text-dark">Project J</div><div data-prevent-flicker="" data-scroll-reveal="p" class="h3 s text-dark">Jubail Island, Abu Dhabi</div>',
    '<div data-prevent-flicker="" data-scroll-reveal="p" class="l1 text-dark">Domaine de Bellevue</div><div data-prevent-flicker="" data-scroll-reveal="p" class="h3 s text-dark">District of Nyon, Vaud</div>'
)

# 11. Section 5 (Architecture)
out = out.replace(
    'We do not subscribe to a single architectural style. Instead, we act as curators—hand-picking the world’s leading architects, interior designers, and landscape artists to shape properties that are uniquely tailored to their setting and purpose.',
    'We do not subscribe to a single architectural dogma. Instead, we act as curators—hand-picking Switzerland’s leading architectural ateliers, interior designers, and master craftsmen to shape properties tailored to their alpine and lakeside settings.'
)
out = out.replace(
    'Whether crafting a private sanctuary, an inspiring workspace, or a monumental hospitality destination, our focus remains absolute: to elevate the human experience through exceptional design, material honesty, and meticulous attention to craft.',
    'Whether crafting a private sanctuary on Lake Geneva, an ultra-contemporary family villa, or an alpine retreat above Lake Lucerne, our focus remains absolute: elevating the human experience through Minergie-certified Swiss standards, natural stone, and meticulous timber craftsmanship.'
)

# 12. Section 6 (Creating Generational Spaces / Purpose) -> Villas du Vallon Feature
out = out.replace(
    'Each project begins with a clear vision tocreate spaces that balance elegance, privacy,and a strong sense of place. The resultisarchitecture that feels timeless andquietly distinctive.',
    'Each Swiss project begins with a clear vision: creating properties that balance discrete privacy, natural light, and generational permanence. Across Lake Geneva and Central Switzerland, we craft residences designed to preserve capital and endure for generations.'
)
# Capsule in Section 6
out = re.sub(
    r'<div class="purpose-s_project b-desk"><a aria-label="Project J" href="/projects/project-j"[^>]*>.*?</a></div>',
    '<div class="purpose-s_project b-desk"><a aria-label="Villas du Vallon" href="villas-de-vallon.html" class="card-capsule w-inline-block"><div class="card-capsule_c"><div class="card-capsule_ico"><div class="ico-16 text-dark"><div class="ico w-embed"><svg width="100%" height="100%" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M10.7811 7.33327L7.20515 3.75726L8.14795 2.81445L13.3334 7.99993L8.14795 13.1853L7.20515 12.2425L10.7811 8.6666H2.66675V7.33327H10.7811Z" fill="currentColor"/></svg></div></div></div><div class="card-capsule_content"><div class="h3 text-dark">Villas du Vallon</div><div class="l1 text-dark">Commugny, Canton de Vaud</div></div></div></a></div>',
    out,
    flags=re.DOTALL
)
# Background Image & Badge in Section 6 -> Villas du Vallon
out = re.sub(
    r'<img src="assets/images/lenval/69f7d28e73a47563bcdae70c_img20%201\.webp"[^>]*?class="img"/>',
    '<img src="assets/images/Villas-de-Vallon-project.webp" loading="eager" data-parallax="img" alt="Villas du Vallon" sizes="100vw" srcset="assets/images/Villas-de-Vallon-project-480x270.webp 480w, assets/images/Villas-de-Vallon-project-980x551.webp 980w, assets/images/Villas-de-Vallon-project-1280x720.webp 1280w, assets/images/Villas-de-Vallon-project.webp 1920w" class="img"/>',
    out
)
# Update Section 6 badge to Villas du Vallon
purpose_idx = out.find('purpose-w')
if purpose_idx != -1:
    sec_end = out.find('</section>', purpose_idx)
    sub = out[purpose_idx:sec_end]
    sub = sub.replace('Domaine de Bellevue', 'Villas du Vallon').replace('District of Nyon, Vaud', 'Commugny, Canton de Vaud')
    out = out[:purpose_idx] + sub + out[sec_end:]


# 13. Section 7 (Services)
out = out.replace(
    'Identifying exceptional land and unique opportunities with the potential to become landmark developments.',
    'Identifying prime Swiss building plots and unique land opportunities across Canton de Vaud and Central Switzerland with the potential to become landmark developments.'
)
out = out.replace(
    'Conducting rigorous financial analysis to evaluate feasibility, manage risk, and maximize long-term value.',
    'Conducting rigorous Swiss financial analysis to evaluate feasibility, manage risk, and maximize long-term generational value.'
)
out = out.replace(
    'Assembling world-class teams of architects, interior designers, landscape architects, and hospitality specialists to bring each vision to life.',
    'Assembling leading Swiss teams of architects (Batineg, IDEAL), structural engineers, landscape artisans, and legal counsel to bring each vision to life.'
)
out = out.replace(
    'Our in-house project management experts oversee every stage of development, ensuring efficient execution, cost optimization, and uncompromising quality.',
    'Our experienced Swiss project managers oversee every stage of development, ensuring strict Swiss building code compliance, cost optimization, and uncompromising quality.'
)
out = out.replace(
    'Developing a strategic exit plan designed to maximize value and achieve our targeted investment returns.',
    'Developing a discreet, high-value acquisition and disposition strategy designed to maximize equity growth and protect generational Swiss capital.'
)
# Services Tab Images -> Authentic Silverpine Swiss Photography
out = re.sub(
    r'<img src="assets/images/lenval/6a6f7b46f7fdfc3470ed2f3f_project-s-4\.webp"[^>]*?class="img"/>',
    '<img src="assets/images/domaine-project-view.webp" loading="eager" alt="Domaine de Bellevue Scenic View" class="img"/>',
    out
)
out = re.sub(
    r'<img src="assets/images/lenval/6a6f7b5b2c071c033534008c_the-den-6\.webp"[^>]*?class="img"/>',
    '<img src="assets/images/image05_sejour-2_final_cropped_processed_by_imagy-1-scaled.webp" loading="eager" alt="Domaine de Bellevue Interior Architecture" class="img"/>',
    out
)
out = re.sub(
    r'<img src="assets/images/lenval/6a7f814c174edb2c4f475306_project-s-9\.webp"[^>]*?class="img"/>',
    '<img src="assets/images/outdoor-vallon.webp" loading="eager" alt="Villas du Vallon Outdoor Architecture" class="img"/>',
    out
)
out = re.sub(
    r'<img src="assets/images/lenval/6a6f7ba2faf835ece0bdee1e_project-j-interior-18\.webp"[^>]*?class="img"/>',
    '<img src="assets/images/interiors-vallon.webp" loading="eager" alt="Villas du Vallon Interior Craftsmanship" class="img"/>',
    out
)
out = re.sub(
    r'<img src="assets/images/lenval/6a6f7bb3d699d52295056f32_the-den-14\.webp"[^>]*?class="img"/>',
    '<img src="assets/images/villon-g1.webp" loading="eager" alt="Villas du Vallon Living Architecture" class="img"/>',
    out
)

# 14. Section 8 (Integrity & Footer)
out = out.replace(
    '“Every Lenval development begins and ends with the highest standards\n                  of integrity”',
    '“Every Silverpine development begins and ends with the highest standards\n                  of Swiss integrity”'
)
out = out.replace(
    '“Every Lenval development begins and ends with the highest standards of integrity”',
    '“Every Silverpine development begins and ends with the highest standards of Swiss integrity”'
)
out = out.replace(
    'Integrity is the foundation of every decision we make. From identifying opportunities and selecting partners to managing construction and delivering completed projects, we are guided by transparency and accountability.',
    'Integrity is the foundation of every decision we make. From identifying land opportunities and selecting Swiss partners to managing construction and delivering completed residences, we are guided by transparency and accountability.'
)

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

# 15. COMPLETE, COMPREHENSIVE FOOTER WITH ALL WEBSITE LINKS
footer_main_regex = re.search(r'(<div class="footer-s_main">.*?<div data-scroll-reveal="ctn" class="footer-s_bot">.*?</div>\s*</div>\s*</div>)', out, re.DOTALL)

complete_footer = '''<div class="footer-s_main"><div class="grid"><div data-scroll-reveal="ctn" class="footer-s_nav-title b-desk"><div class="l1 text-dark">Explore</div></div><div data-scroll-reveal="ctn" class="footer-s_nav"><a aria-label="Home" hover-link="" href="#hero" aria-current="page" class="link w-inline-block w--current"><div class="link_label"><div class="h2">Home</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><a aria-label="About us" hover-link="" href="about.html" class="link w-inline-block"><div class="link_label"><div class="h2">About us</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><a aria-label="Our Projects" hover-link="" href="projects.html" class="link w-inline-block"><div class="link_label"><div class="h2">Our Projects</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><a aria-label="Contact" hover-link="" href="javascript:void(0)" style="pointer-events: none; opacity: 0.55; cursor: default;" class="link w-inline-block"><div class="link_label"><div class="h2">Contact</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a></div><div class="footer-s_officess"><div class="grid _6-columns"><div data-scroll-reveal="ctn" class="footer-s_officess_item"><div class="l1 text-dark">Headquarters</div><div class="u-16"></div><div class="contact-list"><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">M.</div></div><div class="contact-list_item_name"><a hover-link="" href="mailto:info@silverpine.ch" class="link w-inline-block"><div class="link_label"><div class="h3">info@silverpine.ch</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a></div></div><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">P.</div></div><div class="contact-list_item_name"><a hover-link="" href="tel:+41793954958" class="link w-inline-block"><div class="link_label"><div class="h3">+41 79 395 49 58</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a></div></div><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">A.</div></div><div class="contact-list_item_name"><div class="h3 text-dark">Bürgenstockstrasse 52<br/>CH-6373 Ennetbürgen</div></div></div><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">S.</div></div><div class="contact-list_item_name"><div class="h3 text-dark">Switzerland</div></div></div></div><div class="u-48"></div></div><div data-scroll-reveal="ctn" class="footer-s_officess_item"><div class="l1 text-dark">Regions &amp; Social</div><div class="u-16"></div><div class="contact-list"><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">R.</div></div><div class="contact-list_item_name"><div class="h3 text-dark">Lake Geneva &amp; La Côte<br/>District de Nyon, Vaud</div></div></div><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">C.</div></div><div class="contact-list_item_name"><div class="h3 text-dark">Central Switzerland<br/>Nidwalden, Lucerne, Zug</div></div></div><div data-empty="w" class="contact-list_item"><div class="contact-list_item_title"><div class="h3 text-dark">F.</div></div><div class="contact-list_item_name"><div style="display:flex; gap:12px; align-items:center; flex-wrap:wrap;"><a hover-link="" href="https://www.linkedin.com/company/silverpine-real-estate/" target="_blank" rel="noopener" class="link w-inline-block"><div class="link_label"><div class="h3">LinkedIn</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a><span class="text-dark" style="opacity:0.4;">•</span><a hover-link="" href="https://www.instagram.com/silverpine.group" target="_blank" rel="noopener" class="link w-inline-block"><div class="link_label"><div class="h3">Instagram</div></div><div class="link_line"><div hover="line" class="link_line_fill"></div></div></a></div></div></div></div><div class="u-48"></div></div></div></div></div></div><div class="u-192"></div><div data-scroll-reveal="ctn" class="footer-s_bot"><div class="grid"><div class="footer-s_year"><div class="l1 text-dark">©<span data-year="" class="year">2026</span>.</div></div><div class="footer-s_copyright"><div class="l1 text-dark">Silverpine Group AG. All rights reserved</div></div><div class="footer-s_legal"><div class="u-16"></div><div class="legal-cms w-dyn-list"><div data-comma-list="" role="list" class="legal-cms_list w-dyn-items" style="display:flex; gap:16px; align-items:center;"><div role="listitem" class="legal-cms_list_item w-dyn-item"><a hover-nav-item="" href="privacy-policy.html" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Privacy Policy</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Privacy Policy</div></div></div></a></div><span class="l1 text-dark" style="opacity:0.3;">•</span><div role="listitem" class="legal-cms_list_item w-dyn-item"><a hover-nav-item="" href="terms-and-conditions.html" class="nav-item w-inline-block"><div class="nav-item_label"><div class="nav-item_label_text"><div hover="text" class="l1">Terms of Use</div></div><div class="nav-item_label_text is-2"><div hover="text" class="l1">Terms of Use</div></div></div></a></div></div></div></div><div class="footer-s_credits"><div class="l1 text-dark" style="opacity:0.65; text-align:right;">Switzerland • Geneva • Zurich • Zug • Ennetbürgen</div></div></div></div>'''

if footer_main_regex:
    out = out[:footer_main_regex.start()] + complete_footer + out[footer_main_regex.end():]
    print("Found and replaced complete footer successfully!")
else:
    print("WARNING: footer_main_regex did not match!")

# Clean metadata, domain & third party URLs
out = out.replace('data-wf-domain="lenvalproperties.com"', 'data-wf-domain="silverpine.ch"')
out = re.sub(r'<meta property="og:video"[^>]*?>', '', out)
out = re.sub(r'<meta property="og:video:secure_url"[^>]*?>', '', out)
out = re.sub(r'href="[^"]*TERMS_OF_USE_LENVAL\.pdf"', 'href="terms-and-conditions.html"', out)
out = re.sub(r'href="[^"]*PRIVACY_POLICY_LENVAL\.pdf"', 'href="privacy-policy.html"', out)
out = out.replace('https://assets.lenvalproperties.com/tftl-logo_white.json', '')
out = out.replace('utm_source=lenval', 'utm_source=silverpine')

# 16. Contact Modal text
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

# 17. Clean JSON-LD Schema
out = re.sub(r'<script type="application/ld\+json">.*?</script>', '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Silverpine Group AG",
  "url": "https://silverpine.ch",
  "description": "Boutique residential developments and discreet land acquisitions across Canton de Vaud, Lake Geneva, and Central Switzerland. Built with intention, designed to endure.",
  "email": "info@silverpine.ch",
  "telephone": "+41793954958",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Bürgenstockstrasse 52",
    "addressLocality": "Ennetbürgen",
    "postalCode": "6373",
    "addressCountry": "CH"
  },
  "areaServed": ["Canton de Vaud", "Lake Geneva", "Central Switzerland", "Nidwalden", "Lucerne", "Zug"]
}
</script>''', out, flags=re.DOTALL)

# 18. Replace Bottom Scripts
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

# Write to target file
with open(target_file, "w", encoding="utf-8") as f:
    f.write(out)

print(f"Generated {target_file} successfully! Length: {len(out)} bytes")
