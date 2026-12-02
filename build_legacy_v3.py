import re
import os
from shared_springs_header import make_springs_header, SPRINGS_HEADER_CSS, SPRINGS_HEADER_JS

with open('index-legacy.html', 'r', encoding='utf-8') as f:
    html = f.read()

# -------------------------------------------------------------------------
# 1. Head Clean Up & SEO / Open Graph Meta Tags
# -------------------------------------------------------------------------
meta_replacement = """  <title>Silverpine | Creating Generational Spaces in Switzerland</title>
  <meta name="description" content="Silverpine creates exceptional architectural residences in Switzerland, defined by timeless quality, refined Swiss design, and iconic alpine and lakefront locations." />
  <meta name="robots" content="index, follow" />
  <link rel="canonical" href="https://silverpine.ch/" />
  
  <!-- Open Graph -->
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Silverpine | Creating Generational Spaces in Switzerland" />
  <meta property="og:description" content="Exceptional architectural residences in Switzerland. Timeless quality, refined Swiss design, and iconic locations." />
  <meta property="og:url" content="https://silverpine.ch/" />
  <meta property="og:image" content="assets/images/silverpine-open-graph.jpg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:site_name" content="Silverpine" />
  <meta property="og:locale" content="en_CH" />
  
  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Silverpine | Creating Generational Spaces in Switzerland" />
  <meta name="twitter:description" content="Exceptional architectural residences in Switzerland. Timeless quality, refined Swiss design, and iconic locations." />
  <meta name="twitter:image" content="assets/images/silverpine-open-graph.jpg" />"""

html = re.sub(r'<title>.*?</title>', '', html)
html = html.replace('<head>', '<head>\n' + meta_replacement)

# Remove any remaining mentions of Abu Dhabi or Lenval
html = html.replace('Abu Dhabi', 'Switzerland')
html = html.replace('abu dhabi', 'switzerland')
html = html.replace('Lenval Properties', 'Silverpine')
html = html.replace('Lenval', 'Silverpine')

# Remove fluid-cursor canvas/scripts and legacy Biskoui cookie script completely
html = re.sub(r'<canvas[^>]*fluid-cur[^>]*>.*?</canvas>|<canvas[^>]*fluid-cur[^>]*>', '', html)
html = re.sub(r'<script[^>]*fluid-cursor\.js[^>]*></script>', '', html)
html = re.sub(r'<script[^>]*>[^<]*biskoui[^<]*</script>', '', html, flags=re.DOTALL | re.IGNORECASE)

# -------------------------------------------------------------------------
# 2. Hero Section: Cinematic Video Background
# -------------------------------------------------------------------------
hero_video_html = """
<!-- SPRINGS.ESTATE-STYLE LUXURY HERO (EXACT TEXT POSITIONING & VIDEO BACKGROUND) -->
<section class="sp-springs-hero" id="sp-hero-section">
  <!-- Cinematic Video Background behind Home Hero -->
  <div class="sp-springs-hero-media">
    <video autoplay muted loop playsinline poster="assets/images/silverpine-s1.webp" class="sp-springs-hero-video" preload="auto">
      <source src="assets/video/domaine-de-bellevue-project.mp4" type="video/mp4" />
    </video>
    <div class="sp-springs-hero-vignette"></div>
  </div>

  <!-- Springs Caption Stage (100vh) -->
  <div class="sp-springs-hero-caption">
    
    <!-- Middle-Left: Narrative text (Springs text-t1 positioning, clean without eyebrow) -->
    <div class="sp-springs-hero-narrative">
      <p class="sp-springs-hero-desc">
        Shaping exceptional living<br />experiences across Switzerland.
      </p>
      <div class="sp-springs-hero-links">
        <a href="our-projects.html" class="sp-proj-btn sp-proj-btn--light">
          <span>Our Projects</span>
          <span class="arr">&#8599;</span>
        </a>
        <a href="about-us.html" class="sp-proj-btn sp-proj-btn--light">
          <span>About Us</span>
          <span class="arr">&#8599;</span>
        </a>
      </div>
    </div>

    <!-- Bottom-Right: Large Editorial Headline (Springs h0 text-right positioning) -->
    <div class="sp-springs-hero-title-col">
      <h1 class="sp-springs-hero-heading">
        Building quality.<br />
        Designing life.
      </h1>
    </div>

    <!-- Bottom-Left: Minimal Arrow Down Button (Springs l-gallery-next positioning) -->
    <a href="#sp-showcase-anchor" class="sp-springs-hero-scroll-btn" aria-label="Scroll to explore">
      <span class="sp-springs-scroll-arrow">
        <svg width="14" height="16" viewBox="0 0 14 16" fill="none">
          <path d="M7 1v14M1 9l6 6 6-6" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
      </span>
    </a>

  </div>
</section>
<div id="sp-showcase-anchor"></div>
"""

m_sec0 = re.search(r'(<div class=\"et_pb_section_0 et_pb_section.*?)(<div class=\"et_pb_section_1 et_pb_section[^>]*sp-scroll-showcase-section)', html, re.DOTALL)
if m_sec0:
    html = html[:m_sec0.start(1)] + hero_video_html + html[m_sec0.start(2):]

# -------------------------------------------------------------------------
# 3. Off-Screen Menu: Exact Springs.estate Structure
#    - Image spans 100% full screen height from TOP to BOTTOM edge (0 padding, 0 border radius)
#    - NO numbers next to titles
#    - NO bottom footer details / clutter (clean, pure list)
# -------------------------------------------------------------------------
springs_menu_html = """
<!-- SPRINGS.ESTATE-STYLE LUXURY OFF-SCREEN MENU (FULL SCREEN BLEED) -->
<div id="sp-offscreen-menu" class="sp-offscreen-menu" style="display: none;" aria-hidden="true" role="dialog" aria-label="Navigation Menu">
  
  <!-- Floating Top Bar -->
  <div class="sp-menu-top-bar">
    <div class="sp-menu-top-left">
      <button class="sp-menu-close-btn" id="sp-menu-close-btn" aria-label="Close menu">
        <span class="sp-menu-close-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.25">
            <line x1="4" y1="4" x2="20" y2="20"></line>
            <line x1="20" y1="4" x2="4" y2="20"></line>
          </svg>
        </span>
        <span class="sp-menu-close-label">CLOSE</span>
      </button>
    </div>
    
    <div class="sp-menu-top-center">
      <a href="index.html" class="sp-menu-brand-link" aria-label="Silverpine Home">
        <img src="assets/images/Silverpine-logo.webp" alt="Silverpine" class="sp-menu-brand-logo" />
      </a>
    </div>
    
    <div class="sp-menu-top-right">
      <a href="contact-us.html" class="sp-proj-btn sp-proj-btn--light sp-menu-top-contact">
        <span>Get in Touch</span>
        <span class="arr">&#8599;</span>
      </a>
    </div>
  </div>

  <!-- Full-Screen Split View -->
  <div class="sp-menu-split">
    
    <!-- Left Column: Pure Navigation Links (No Numbers, No Bottom Clutter) -->
    <div class="sp-menu-list-col">
      <nav class="sp-menu-nav" aria-label="Main Navigation">
        <ul class="sp-menu-nav-list" id="sp-menu-nav-list">
          <li class="sp-menu-nav-item is-active" data-index="0">
            <a href="index.html" class="sp-menu-nav-link">Home</a>
          </li>
          <li class="sp-menu-nav-item" data-index="1">
            <a href="about-us.html" class="sp-menu-nav-link">About Us</a>
          </li>
          <li class="sp-menu-nav-item" data-index="2">
            <a href="our-projects.html" class="sp-menu-nav-link">Our Projects</a>
          </li>
          <li class="sp-menu-nav-item" data-index="3">
            <a href="land-acquisition.html" class="sp-menu-nav-link">Land Acquisition</a>
          </li>
          <li class="sp-menu-nav-item" data-index="4">
            <a href="contact-us.html" class="sp-menu-nav-link">Contact Us</a>
          </li>
        </ul>
      </nav>
    </div>

    <!-- Right Column: Edge-to-Edge Full Screen Height Image (Top to Bottom of Full Screen) -->
    <div class="sp-menu-images-col" id="sp-menu-images-col">
      
      <!-- Slide 0: Home -->
      <div class="sp-menu-img-item is-active" data-index="0">
        <img src="assets/images/silverpine-s1.webp" alt="Silverpine Architecture" class="sp-menu-full-img" loading="lazy" />
        <div class="sp-menu-img-overlay"></div>
      </div>
      
      <!-- Slide 1: About Us -->
      <div class="sp-menu-img-item" data-index="1">
        <img src="assets/images/menu-about-us.webp" alt="Stefan Meister Silverpine" class="sp-menu-full-img" loading="lazy" />
        <div class="sp-menu-img-overlay"></div>
      </div>
      
      <!-- Slide 2: Our Projects -->
      <div class="sp-menu-img-item" data-index="2">
        <img src="assets/images/domaine-project-view.webp" alt="Swiss Portfolio" class="sp-menu-full-img" loading="lazy" />
        <div class="sp-menu-img-overlay"></div>
      </div>
      
      <!-- Slide 3: Land Acquisition -->
      <div class="sp-menu-img-item" data-index="3">
        <img src="assets/images/carousel-house-04.jpg" alt="Land Acquisition Switzerland" class="sp-menu-full-img" loading="lazy" />
        <div class="sp-menu-img-overlay"></div>
      </div>
      
      <!-- Slide 4: Contact Us -->
      <div class="sp-menu-img-item" data-index="4">
        <img src="assets/images/contact-gallery.webp" alt="Silverpine Headquarters" class="sp-menu-full-img" loading="lazy" />
        <div class="sp-menu-img-overlay"></div>
      </div>
      
    </div>

  </div>
</div>
"""

m_header = re.search(r'<header class="et-l et-l--header">.*?</header>', html, re.DOTALL)
if m_header:
    html = html[:m_header.start()] + make_springs_header("index.html", start_dark=True) + "\n" + springs_menu_html + html[m_header.end():]
else:
    m_menu = re.search(r'(<div class="et_pb_section_1_tb_header et_pb_section.*?)(</header>)', html, re.DOTALL)
    if m_menu:
        html = html[:m_menu.start(1)] + springs_menu_html + html[m_menu.start(2):]

# -------------------------------------------------------------------------
# 4. Footer: Authentic Original Silverpine Footer
# -------------------------------------------------------------------------
original_footer_html = """
<!-- AUTHENTIC ORIGINAL SILVERPINE WEBSITE FOOTER -->
<footer class="sp-original-footer">
  <div class="sp-footer-container">
    <div class="sp-footer-grid">
      
      <!-- Brand & Social -->
      <div class="sp-footer-brand-col">
        <a href="index.html" class="sp-footer-logo-link" aria-label="Silverpine Home">
          <img src="assets/images/Silverpine-NLfooter.png" alt="Silverpine AG" class="sp-footer-logo-img" width="180" height="23" />
        </a>
        <p class="sp-footer-brand-desc">
          Creating enduring architectural landmarks in Switzerland. Dedicated to uncompromising craftsmanship, timeless design, and iconic alpine and lakefront spaces.
        </p>
        <div class="sp-footer-social-row">
          <a href="https://www.linkedin.com/company/silverpine-real-estate/" class="sp-footer-social-link" target="_blank" rel="noopener" aria-label="Follow Silverpine on LinkedIn">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
              <path d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z"/>
            </svg>
          </a>
          <a href="https://www.instagram.com/silverpine.group" class="sp-footer-social-link" target="_blank" rel="noopener" aria-label="Follow Silverpine on Instagram">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect>
              <path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"></path>
              <line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line>
            </svg>
          </a>
        </div>
      </div>
      
      <!-- Explore -->
      <div class="sp-footer-col">
        <h3>Explore</h3>
        <ul class="sp-footer-nav-list">
          <li><a href="index.html">Home</a></li>
          <li><a href="about-us.html">About Us</a></li>
          <li><a href="our-projects.html">Our Projects</a></li>
          <li><a href="land-acquisition.html">Land Acquisition</a></li>
          <li><a href="contact-us.html">Contact Us</a></li>
        </ul>
      </div>
      
      <!-- Projects -->
      <div class="sp-footer-col">
        <h3>Projects</h3>
        <ul class="sp-footer-nav-list">
          <li><a href="domaine-de-bellevue.html">Domaine de Bellevue</a></li>
          <li><a href="villas-de-vallon.html">Villas du Vallon</a></li>
        </ul>
      </div>
      
      <!-- Contact -->
      <div class="sp-footer-col">
        <h3>Contact Us</h3>
        <div class="sp-footer-address-block">
          <p>
            Silverpine AG<br />
            Bürgenstockstrasse 52<br />
            CH - 6373 Ennetbürgen
          </p>
          <p>
            <a href="tel:+41793954958">+41 79 395 49 58</a><br />
            <a href="mailto:info@silverpine.ch">info@silverpine.ch</a>
          </p>
        </div>
      </div>
      
    </div>
    
    <!-- Bottom Legal Bar -->
    <div class="sp-footer-bottom-bar">
      <div>Copyright © 2026 Silverpine AG. All rights reserved.</div>
      <div class="sp-footer-legal-links">
        <a href="privacy-policy.html">Privacy Policy</a>
        <a href="terms-and-conditions.html">Terms of Use</a>
      </div>
    </div>
  </div>
</footer>
"""

ig_reels_section_html = """
<!-- =========================================================================
     INSTAGRAM REELS LOOPING SHOWCASE (@silverpine.group)
     ========================================================================= -->
<section class="sp-ig-reels-section" id="sp-ig-reels-section" aria-label="Follow Our Journey on Instagram">
  <div class="sp-ig-reels-container">
    <div class="sp-ig-reels-head">
      <div>
        <h2 class="sp-ig-reels-title">Follow Our Journey</h2>
        <a href="https://www.instagram.com/silverpine.group" target="_blank" rel="noopener" class="sp-ig-handle-link">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"></path><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line></svg>
          <span>@silverpine.group</span>
          <span class="arr" aria-hidden="true">&#8599;</span>
        </a>
      </div>
      <a href="https://www.instagram.com/silverpine.group/reels/" target="_blank" rel="noopener" class="sp-proj-btn sp-ig-follow-btn">
        <span>View on Instagram</span>
        <span class="arr" aria-hidden="true">&#8599;</span>
      </a>
    </div>

    <div class="sp-ig-reels-grid">
      <!-- Reel 1 -->
      <a href="https://www.instagram.com/silverpine.group/reel/DfCv14EoHSz/" target="_blank" rel="noopener" class="sp-reel-card" aria-label="Watch Domaine de Bellevue Reel on Instagram">
        <video class="sp-reel-video" autoplay muted loop playsinline preload="metadata" poster="assets/video/reels/reel-1.jpg">
          <source src="assets/video/reels/reel-1.mp4" type="video/mp4" />
        </video>
        <div class="sp-reel-scrim" aria-hidden="true"></div>
        <span class="sp-reel-badge" aria-hidden="true">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5"></rect><path d="M10 8l6 4-6 4V8z" fill="currentColor" stroke="none"></path></svg>
        </span>
        <div class="sp-reel-caption">
          <span class="sp-reel-loc">Tr&eacute;lex (VD)</span>
          <span class="sp-reel-name">Domaine de Bellevue</span>
        </div>
      </a>

      <!-- Reel 2 -->
      <a href="https://www.instagram.com/silverpine.group/reel/DeZ45xwOJXA/" target="_blank" rel="noopener" class="sp-reel-card" aria-label="Watch Private Garden Villas Reel on Instagram">
        <video class="sp-reel-video" autoplay muted loop playsinline preload="metadata" poster="assets/video/reels/reel-2.jpg">
          <source src="assets/video/reels/reel-2.mp4" type="video/mp4" />
        </video>
        <div class="sp-reel-scrim" aria-hidden="true"></div>
        <span class="sp-reel-badge" aria-hidden="true">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5"></rect><path d="M10 8l6 4-6 4V8z" fill="currentColor" stroke="none"></path></svg>
        </span>
        <div class="sp-reel-caption">
          <span class="sp-reel-loc">Tr&eacute;lex (VD)</span>
          <span class="sp-reel-name">Private Garden Living</span>
        </div>
      </a>

      <!-- Reel 3 -->
      <a href="https://www.instagram.com/silverpine.group/reel/Dd_Yf2jur9k/" target="_blank" rel="noopener" class="sp-reel-card" aria-label="Watch Construction Progress Reel on Instagram">
        <video class="sp-reel-video" autoplay muted loop playsinline preload="metadata" poster="assets/video/reels/reel-3.jpg">
          <source src="assets/video/reels/reel-3.mp4" type="video/mp4" />
        </video>
        <div class="sp-reel-scrim" aria-hidden="true"></div>
        <span class="sp-reel-badge" aria-hidden="true">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5"></rect><path d="M10 8l6 4-6 4V8z" fill="currentColor" stroke="none"></path></svg>
        </span>
        <div class="sp-reel-caption">
          <span class="sp-reel-loc">Tr&eacute;lex (VD)</span>
          <span class="sp-reel-name">Construction Progress</span>
        </div>
      </a>

      <!-- Reel 4 -->
      <a href="https://www.instagram.com/silverpine.group/reel/Dd3GvXPui4i/" target="_blank" rel="noopener" class="sp-reel-card" aria-label="Watch Villas du Vallon Reel on Instagram">
        <video class="sp-reel-video" autoplay muted loop playsinline preload="metadata" poster="assets/video/reels/reel-4.jpg">
          <source src="assets/video/reels/reel-4.mp4" type="video/mp4" />
        </video>
        <div class="sp-reel-scrim" aria-hidden="true"></div>
        <span class="sp-reel-badge" aria-hidden="true">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5"></rect><path d="M10 8l6 4-6 4V8z" fill="currentColor" stroke="none"></path></svg>
        </span>
        <div class="sp-reel-caption">
          <span class="sp-reel-loc">Nyon (VD)</span>
          <span class="sp-reel-name">Villas du Vallon</span>
        </div>
      </a>
    </div>
  </div>
</section>
"""

m_foot = re.search(r'(<footer class=\"et-l et-l--footer sp-lenval-footer\".*?</footer>)', html, re.DOTALL)
if m_foot:
    html = html[:m_foot.start(1)] + ig_reels_section_html + "\n" + original_footer_html + html[m_foot.end(1):]

# -------------------------------------------------------------------------
# 5. Inject CSS & JS for Video Hero, Springs Menu & Original Footer
#    (NO weird mouse effects, NO parallax lag, 100% full-bleed height image)
# -------------------------------------------------------------------------
styles_and_scripts = """
<style id="sp-v3-custom-styles">
/* ==========================================================================
   SPRINGS.ESTATE-STYLE HERO LAYOUT (TEXT POSITIONING & VIDEO BACKGROUND)
   ========================================================================== */
.sp-springs-hero {
  position: relative !important;
  width: 100vw !important;
  height: 100vh !important;
  min-height: 700px !important;
  margin: 0 !important;
  padding: 0 !important;
  overflow: hidden !important;
  background-color: #2d2d2d !important;
  box-sizing: border-box !important;
}

.sp-springs-hero-media {
  position: absolute !important;
  inset: 0 !important;
  width: 100% !important;
  height: 100% !important;
  z-index: 1 !important;
  overflow: hidden !important;
}

.sp-springs-hero-video {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  object-position: center !important;
  transform: scale(1.02) !important;
}

.sp-springs-hero-vignette {
  position: absolute !important;
  inset: 0 !important;
  background:
    radial-gradient(ellipse at 85% 85%, rgba(32, 32, 32, 0.45) 0%, transparent 60%),
    radial-gradient(ellipse at 15% 50%, rgba(32, 32, 32, 0.5) 0%, transparent 65%),
    linear-gradient(180deg, rgba(32, 32, 32, 0.45) 0%, rgba(32, 32, 32, 0.1) 40%, rgba(32, 32, 32, 0.72) 100%),
    linear-gradient(90deg, rgba(32, 32, 32, 0.55) 0%, transparent 55%, rgba(32, 32, 32, 0.45) 100%) !important;
  z-index: 2 !important;
  pointer-events: none !important;
}

/* Caption Stage: Full 100vh viewport */
.sp-springs-hero-caption {
  position: relative !important;
  width: 100% !important;
  height: 100% !important;
  z-index: 5 !important;
  box-sizing: border-box !important;
  pointer-events: none !important;
}

/* Middle-Left: Springs text-t1 positioning */
.sp-springs-hero-narrative {
  position: absolute !important;
  top: 50% !important;
  transform: translateY(-50%) !important;
  left: clamp(28px, 6vw, 90px) !important;
  max-width: clamp(320px, 31vw, 450px) !important;
  box-sizing: border-box !important;
  pointer-events: auto !important;
  z-index: 6 !important;
}

.sp-springs-hero-eyebrow {
  display: inline-block !important;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11px !important;
  font-weight: 600 !important;
  letter-spacing: 0.22em !important;
  text-transform: uppercase !important;
  color: rgba(247, 246, 244, 0.78) !important;
  margin-bottom: 16px !important;
}

.sp-springs-hero-desc {
  font-family: "TT Commons Pro", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: clamp(15px, 1.3vw, 18px) !important;
  font-weight: 300 !important;
  line-height: 1.55 !important;
  letter-spacing: -0.015em !important;
  color: #ffffff !important;
  margin: 0 0 28px 0 !important;
  text-shadow: 0 2px 14px rgba(0, 0, 0, 0.5) !important;
}

.sp-springs-hero-links {
  display: flex !important;
  align-items: center !important;
  gap: 14px !important;
  flex-wrap: wrap !important;
}

.sp-springs-hero-btn-pill {
  display: inline-flex !important;
  align-items: center !important;
  gap: 10px !important;
  background-color: #ffffff !important;
  color: #2d2d2d !important;
  padding: 13px 26px !important;
  border-radius: 2px !important;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11px !important;
  font-weight: 600 !important;
  letter-spacing: 0.16em !important;
  text-transform: uppercase !important;
  text-decoration: none !important;
  transition: all 0.3s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
  box-shadow: 0 4px 18px rgba(0, 0, 0, 0.25) !important;
}

.sp-springs-hero-btn-pill:hover {
  background-color: #2d2d2d !important;
  color: #ffffff !important;
  transform: translateY(-2px) !important;
  box-shadow: 0 8px 22px rgba(0, 0, 0, 0.35) !important;
}

.sp-springs-hero-btn-ghost {
  display: inline-flex !important;
  align-items: center !important;
  background-color: rgba(32, 32, 32, 0.3) !important;
  color: #ffffff !important;
  backdrop-filter: blur(8px) !important;
  -webkit-backdrop-filter: blur(8px) !important;
  padding: 13px 24px !important;
  border: 1px solid rgba(255, 255, 255, 0.28) !important;
  border-radius: 2px !important;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.16em !important;
  text-transform: uppercase !important;
  text-decoration: none !important;
  transition: all 0.3s ease !important;
}

.sp-springs-hero-btn-ghost:hover {
  background-color: rgba(255, 255, 255, 0.15) !important;
  border-color: #ffffff !important;
  transform: translateY(-2px) !important;
}

/* Bottom-Right: Springs h0 text-right positioning (Refined balanced scale) */
.sp-springs-hero-title-col {
  position: absolute !important;
  bottom: clamp(36px, 6vh, 76px) !important;
  right: clamp(28px, 6vw, 90px) !important;
  text-align: right !important;
  max-width: clamp(440px, 54vw, 760px) !important;
  pointer-events: auto !important;
  z-index: 6 !important;
}

.sp-springs-hero-heading {
  font-family: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", "Playfair Display", Georgia, serif !important;
  font-size: clamp(34px, 4.1vw, 58px) !important;
  font-weight: 300 !important;
  line-height: 1.02 !important;
  letter-spacing: -0.02em !important;
  color: #ffffff !important;
  margin: 0 !important;
  padding: 0 !important;
  text-transform: none !important;
  text-shadow: 0 4px 36px rgba(0, 0, 0, 0.45) !important;
}

/* Bottom-Left: Springs l-gallery-next positioning */
.sp-springs-hero-scroll-btn {
  position: absolute !important;
  bottom: clamp(36px, 6vh, 76px) !important;
  left: clamp(28px, 6vw, 90px) !important;
  width: 50px !important;
  height: 50px !important;
  border-radius: 50% !important;
  border: 1px solid rgba(255, 255, 255, 0.32) !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  color: #ffffff !important;
  text-decoration: none !important;
  pointer-events: auto !important;
  z-index: 6 !important;
  background: rgba(32, 32, 32, 0.25) !important;
  backdrop-filter: blur(8px) !important;
  -webkit-backdrop-filter: blur(8px) !important;
  transition: all 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-springs-hero-scroll-btn:hover {
  border-color: #ffffff !important;
  color: #ffffff !important;
  background: rgba(32, 32, 32, 0.55) !important;
  transform: translateY(4px) !important;
}

.sp-springs-scroll-arrow {
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  width: 14px !important;
  height: 16px !important;
}

/* Mobile Responsiveness (< 960px) */
@media (max-width: 960px) {
  .sp-springs-hero {
    height: auto !important;
    min-height: 100vh !important;
  }
  .sp-springs-hero-caption {
    position: relative !important;
    display: flex !important;
    flex-direction: column !important;
    justify-content: flex-end !important;
    padding: 140px 24px 40px !important;
    min-height: 100vh !important;
  }
  .sp-springs-hero-narrative {
    position: static !important;
    transform: none !important;
    max-width: 100% !important;
    margin-bottom: 32px !important;
  }
  .sp-springs-hero-title-col {
    position: static !important;
    text-align: left !important;
    max-width: 100% !important;
    margin-bottom: 36px !important;
  }
  .sp-springs-hero-heading {
    font-size: clamp(38px, 10vw, 56px) !important;
    line-height: 1.0 !important;
    text-align: left !important;
  }
  .sp-springs-hero-scroll-btn {
    position: static !important;
  }
}



/* ==========================================================================
   HOME SCROLL WORD-BY-WORD REVEAL STATEMENT (COMPACT, NON-BLOCKING)
   Pure white background (#ffffff), centered Ivy Mode text illuminating word-by-word on scroll
   ========================================================================== */
.sp-home-scroll-quote {
  position: relative !important;
  height: auto !important;
  background-color: #ffffff !important;
  color: #2d2d2d !important;
  border-bottom: none !important;
}

.sp-home-scroll-sticky {
  position: relative !important;
  height: auto !important;
  width: 100% !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  padding: clamp(96px, 12vh, 144px) clamp(24px, 5vw, 56px) clamp(88px, 11vh, 132px) !important;
  background-color: #ffffff !important;
  box-sizing: border-box !important;
}

.sp-home-scroll-inner {
  max-width: 920px !important;
  margin: 0 auto !important;
  text-align: center !important;
}

.sp-home-scroll-text {
  font-family: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", Georgia, serif !important;
  font-size: clamp(25px, 2.85vw, 42px) !important;
  font-weight: 300 !important;
  line-height: 1.34 !important;
  letter-spacing: -0.015em !important;
  color: #2d2d2d !important;
  margin: 0 !important;
}

.sp-home-scroll-word {
  display: inline !important;
  color: rgba(45, 45, 45, 0.14);
  will-change: color;
}

@media (max-width: 900px) {
  .sp-home-scroll-sticky {
    padding: 76px 24px 64px !important;
  }
}

/* ==========================================================================
   SHOWCASE IMAGE UNDER HOME SCROLL STATEMENT
   Pure white canvas (#ffffff) + scroll-driven expansion to full 100vw edge-to-edge & zoom
   ========================================================================== */
.sp-scroll-showcase-section {
  padding-top: 0 !important;
  padding-bottom: 0 !important;
  margin-bottom: 0 !important;
  background-color: #ffffff !important;
  overflow-x: clip !important;
}

.sp-scroll-showcase-section .sp-intro-row {
  display: none !important;
}

.sp-showcase-image-row {
  width: 100vw !important;
  max-width: 100vw !important;
  margin: 0 !important;
  padding: 0 !important;
  box-sizing: border-box !important;
  position: relative !important;
  left: 50% !important;
  transform: translateX(-50%) !important;
}

.sp-showcase-image-wrap {
  width: 100% !important;
  aspect-ratio: 16 / 9 !important;
  max-height: 88vh !important;
  height: auto !important;
  overflow: hidden !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  position: relative !important;
  background-color: #f0f0f0 !important;
  clip-path: inset(0 10% 0 10%);
  will-change: clip-path;
}

.sp-showcase-image {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  object-position: center !important;
  display: block !important;
  transform: scale(1);
  will-change: transform;
}

@media (max-width: 980px) {
  .sp-showcase-image-wrap {
    clip-path: inset(0 6% 0 6%);
  }
}

@media (max-width: 768px) {
  .sp-showcase-image-wrap {
    clip-path: inset(0 4% 0 4%);
  }
}

/* ==========================================================================
   UNIFIED EDITORIAL BUTTON SYSTEM — EXACT IMAGE 3 STYLE (LABEL     ↗ / LINE)
   ========================================================================== */
.sp-proj-btn,
.sp-tova-btn,
.sp-insta-cta-btn,
.sp-btn-gold,
.sp-btn-outline-light,
.sp-btn-submit-land,
a.et_pb_button,
.et_pb_button_module_wrapper a.et_pb_button {
  display: inline-flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  min-width: 175px !important;
  gap: 36px !important;
  padding: 8px 0 9px 0 !important;
  border: none !important;
  border-bottom: 1px solid rgba(45, 45, 45, 0.35) !important;
  border-radius: 0 !important;
  background: transparent !important;
  background-color: transparent !important;
  backdrop-filter: none !important;
  -webkit-backdrop-filter: none !important;
  box-shadow: none !important;
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.14em !important;
  text-transform: uppercase !important;
  color: #2d2d2d !important;
  text-decoration: none !important;
  line-height: 1.25 !important;
  position: relative !important;
  cursor: pointer !important;
  transition: color 0.35s ease, border-color 0.35s ease !important;
  margin-top: 0 !important;
}

.sp-proj-btn::before,
.sp-tova-btn::before,
.sp-insta-cta-btn::before,
a.et_pb_button::before {
  display: none !important;
  content: none !important;
}

.sp-proj-btn::after,
.sp-tova-btn::after,
.sp-insta-cta-btn::after,
.sp-btn-gold::after,
.sp-btn-outline-light::after,
.sp-btn-submit-land::after,
a.et_pb_button::after {
  content: '' !important;
  display: block !important;
  position: absolute !important;
  bottom: -1px !important;
  left: 0 !important;
  right: auto !important;
  top: auto !important;
  width: 0 !important;
  height: 1.5px !important;
  margin: 0 !important;
  padding: 0 !important;
  opacity: 1 !important;
  background-color: #2d2d2d !important;
  transition: width 0.38s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-proj-btn:hover,
.sp-tova-btn:hover,
.sp-insta-cta-btn:hover,
.sp-btn-gold:hover,
.sp-btn-outline-light:hover,
.sp-btn-submit-land:hover,
a.et_pb_button:hover {
  background: transparent !important;
  background-color: transparent !important;
  color: #000000 !important;
  transform: none !important;
  box-shadow: none !important;
  padding: 8px 0 9px 0 !important;
}

.sp-proj-btn:hover::after,
.sp-tova-btn:hover::after,
.sp-insta-cta-btn:hover::after,
.sp-btn-gold:hover::after,
.sp-btn-outline-light:hover::after,
.sp-btn-submit-land:hover::after,
a.et_pb_button:hover::after {
  width: 100% !important;
}

.sp-proj-btn span.arr,
.sp-tova-btn span.arr,
.sp-insta-cta-btn span.arr,
.sp-btn-gold span.arr,
.sp-btn-outline-light span.arr,
.sp-btn-submit-land span.arr,
a.et_pb_button span.arr {
  display: inline-block !important;
  font-size: 13px !important;
  font-weight: 400 !important;
  color: #2d2d2d !important;
  line-height: 1 !important;
  transition: transform 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99), color 0.35s ease !important;
}

.sp-proj-btn:hover span.arr,
.sp-tova-btn:hover span.arr,
.sp-insta-cta-btn:hover span.arr,
.sp-btn-gold:hover span.arr,
.sp-btn-outline-light:hover span.arr,
.sp-btn-submit-land:hover span.arr,
a.et_pb_button:hover span.arr {
  transform: translate(3px, -3px) !important;
  color: #000000 !important;
}

/* Light-on-Dark variant (Home Hero, Dream Section, Off-Screen Menu, Dark Sections) */
.sp-proj-btn--light,
.sp-menu-top-contact,
.sp-springs-hero .sp-proj-btn,
.sp-dream-cta-section .sp-proj-btn,
.sp-land-hero .sp-btn-gold,
.sp-land-hero .sp-btn-outline-light,
.sp-dark-section .sp-proj-btn {
  color: #ffffff !important;
  border-bottom-color: rgba(255, 255, 255, 0.45) !important;
  margin-bottom: 0 !important;
}

.sp-proj-btn--light::after,
.sp-menu-top-contact::after,
.sp-springs-hero .sp-proj-btn::after,
.sp-dream-cta-section .sp-proj-btn::after,
.sp-land-hero .sp-btn-gold::after,
.sp-land-hero .sp-btn-outline-light::after,
.sp-dark-section .sp-proj-btn::after {
  background-color: #ffffff !important;
}

.sp-proj-btn--light:hover,
.sp-menu-top-contact:hover,
.sp-springs-hero .sp-proj-btn:hover,
.sp-dream-cta-section .sp-proj-btn:hover,
.sp-land-hero .sp-btn-gold:hover,
.sp-land-hero .sp-btn-outline-light:hover,
.sp-dark-section .sp-proj-btn:hover {
  color: #ffffff !important;
  background: transparent !important;
  background-color: transparent !important;
  border-color: rgba(255, 255, 255, 0.45) !important;
}

.sp-proj-btn--light span.arr,
.sp-menu-top-contact span.arr,
.sp-springs-hero .sp-proj-btn span.arr,
.sp-dream-cta-section .sp-proj-btn span.arr,
.sp-land-hero .sp-btn-gold span.arr,
.sp-land-hero .sp-btn-outline-light span.arr,
.sp-dark-section .sp-proj-btn span.arr {
  color: #ffffff !important;
}

.sp-proj-btn--light:hover span.arr,
.sp-menu-top-contact:hover span.arr,
.sp-springs-hero .sp-proj-btn:hover span.arr,
.sp-dream-cta-section .sp-proj-btn:hover span.arr,
.sp-land-hero .sp-btn-gold:hover span.arr,
.sp-land-hero .sp-btn-outline-light:hover span.arr,
.sp-dark-section .sp-proj-btn:hover span.arr {
  color: #ffffff !important;
  transform: translate(3px, -3px) !important;
}

/* Contact Form 7 Submit Inputs — same Image 3 crisp bottom-line aesthetic */
input.wpcf7-submit,
input[type="submit"].wpcf7-form-control {
  display: inline-flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  min-width: 185px !important;
  padding: 8px 0 9px 0 !important;
  border: none !important;
  border-bottom: 1px solid rgba(45, 45, 45, 0.45) !important;
  border-radius: 0 !important;
  background: transparent !important;
  background-color: transparent !important;
  box-shadow: none !important;
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.14em !important;
  text-transform: uppercase !important;
  color: #2d2d2d !important;
  cursor: pointer !important;
  transition: border-color 0.35s ease, color 0.35s ease !important;
  width: auto !important;
}

input.wpcf7-submit:hover,
input[type="submit"].wpcf7-form-control:hover {
  border-bottom-color: #2d2d2d !important;
  color: #000000 !important;
  background: transparent !important;
  background-color: transparent !important;
}

/* Spacing between hero editorial links */
.sp-springs-hero-links {
  display: flex !important;
  align-items: center !important;
  gap: 32px !important;
  flex-wrap: wrap !important;
}

/* Home Hero buttons: Tight underline hugging label + visible arrow */
.sp-springs-hero .sp-proj-btn {
  min-width: 0 !important;
  gap: 14px !important;
}

.sp-springs-hero .sp-proj-btn span.arr {
  opacity: 1 !important;
  transform: translate(0, 0) !important;
  transition: transform 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99), color 0.35s ease !important;
}

.sp-springs-hero .sp-proj-btn:hover span.arr {
  opacity: 1 !important;
  transform: translate(3px, -3px) !important;
}

/* Remove all orange/gold decorative marks & italics on Home page quote */
.sp-tova-quote-line {
  display: none !important;
}
.sp-tova-quote-text {
  font-style: normal !important;
}
.sp-expand-eyebrow {
  color: #ffffff !important;
}

/* ==========================================================================
   HOME FULL-BLEED ARCHITECTURAL STATEMENT (Dream Home Process)
   Modeled after full-bleed outdoor architectural interlude (right-half editorial column + center vertical/diagonal hairlines)
   ========================================================================== */
.sp-dream-cta-section {
  position: relative !important;
  width: 100% !important;
  min-height: 92vh !important;
  display: flex !important;
  align-items: center !important;
  overflow: hidden !important;
  background-color: #2d2d2d !important;
  padding: clamp(96px, 12vh, 160px) clamp(24px, 5vw, 64px) !important;
  box-sizing: border-box !important;
}

.sp-dream-cta-bg {
  position: absolute !important;
  inset: 0 !important;
  z-index: 1 !important;
}

.sp-dream-cta-bg img {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  object-position: center !important;
  display: block !important;
}

.sp-dream-cta-scrim {
  position: absolute !important;
  inset: 0 !important;
  z-index: 2 !important;
  background:
    linear-gradient(90deg, rgba(32, 32, 32, 0.12) 0%, rgba(32, 32, 32, 0.42) 48%, rgba(32, 32, 32, 0.68) 100%),
    linear-gradient(180deg, rgba(32, 32, 32, 0.38) 0%, rgba(32, 32, 32, 0.22) 50%, rgba(32, 32, 32, 0.56) 100%) !important;
  pointer-events: none !important;
}

.sp-dream-cta-lines {
  position: absolute !important;
  inset: 0 !important;
  z-index: 3 !important;
  pointer-events: none !important;
  overflow: hidden !important;
}

.sp-dream-v-line {
  position: absolute !important;
  top: 0 !important;
  bottom: 0 !important;
  left: 50% !important;
  width: 1px !important;
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.34) 0%, rgba(255, 255, 255, 0.14) 100%) !important;
}

.sp-dream-d-line {
  position: absolute !important;
  top: 0 !important;
  left: 50% !important;
  width: 1px !important;
  height: 150% !important;
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.22) 0%, rgba(255, 255, 255, 0) 80%) !important;
  transform-origin: top left !important;
  transform: rotate(-32deg) translateY(-10%) !important;
}

.sp-dream-cta-inner {
  position: relative !important;
  z-index: 5 !important;
  width: 100% !important;
  max-width: 1360px !important;
  margin: 0 auto !important;
  display: grid !important;
  grid-template-columns: 1fr 1fr !important;
  box-sizing: border-box !important;
}

.sp-dream-cta-col {
  grid-column: 2 / 3 !important;
  padding-left: clamp(28px, 4vw, 64px) !important;
  max-width: 600px !important;
  box-sizing: border-box !important;
}

.sp-dream-cta-title {
  font-family: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", Georgia, serif !important;
  font-size: clamp(32px, 4vw, 58px) !important;
  font-weight: 300 !important;
  line-height: 1.08 !important;
  letter-spacing: -0.015em !important;
  color: #ffffff !important;
  margin: 0 0 clamp(32px, 5vh, 52px) 0 !important;
  text-shadow: 0 4px 28px rgba(0, 0, 0, 0.35) !important;
}

.sp-dream-cta-desc {
  font-family: "Montserrat", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
  font-size: clamp(14px, 1.1vw, 15.5px) !important;
  font-weight: 300 !important;
  line-height: 1.8 !important;
  color: rgba(247, 246, 244, 0.92) !important;
  margin: 0 0 34px 0 !important;
  max-width: 470px !important;
  text-shadow: 0 2px 14px rgba(0, 0, 0, 0.4) !important;
}

.sp-dream-cta-action {
  display: flex !important;
  align-items: center !important;
}

@media (max-width: 960px) {
  .sp-dream-cta-section {
    min-height: 75vh !important;
  }
  .sp-dream-v-line,
  .sp-dream-d-line {
    display: none !important;
  }
  .sp-dream-cta-inner {
    grid-template-columns: 1fr !important;
  }
  .sp-dream-cta-col {
    grid-column: 1 / 2 !important;
    padding-left: 0 !important;
    max-width: 100% !important;
  }
}


/* ==========================================================================
   ZERO-GAP FULL-HEIGHT ARCHITECTURAL LINES (HOME PAGE)
   Every section with vertical lines runs edge-to-edge across the entire section
   ========================================================================== */
.sp-tova-editorial-section {
  padding-top: 0 !important;
  padding-bottom: 0 !important;
}

.sp-tova-media-col,
.sp-tova-credit-col,
.sp-tova-content-col {
  padding-top: 120px !important;
  padding-bottom: 130px !important;
}

.sp-tova-hairline {
  top: 0 !important;
  bottom: 0 !important;
  height: 100% !important;
  transform: scaleY(1) !important;
}

/* Current Projects: Full-bleed left-to-right horizontal lines & continuous center vertical hairline */
.sp-projects-showcase-section {
  padding-top: 90px !important;
  padding-bottom: 0 !important;
  border-bottom: 1px solid #e6e6e6 !important;
  overflow-x: clip !important;
}

.sp-projects-section-header {
  position: relative !important;
  margin-bottom: 0 !important;
  border-bottom: none !important;
}

.sp-projects-section-header::after {
  content: "" !important;
  position: absolute !important;
  left: 50% !important;
  bottom: 0 !important;
  width: 100vw !important;
  transform: translateX(-50%) !important;
  height: 1px !important;
  background-color: #e6e6e6 !important;
  pointer-events: none !important;
}

.sp-gallery-project {
  margin-bottom: 0 !important;
  padding-top: 72px !important;
  padding-bottom: 110px !important;
}

.sp-gallery-project:not(:last-child) {
  border-bottom: none !important;
}

.sp-gallery-project:not(:last-child)::before {
  content: "" !important;
  position: absolute !important;
  left: 50% !important;
  bottom: 0 !important;
  width: 100vw !important;
  transform: translateX(-50%) !important;
  height: 1px !important;
  background-color: #e6e6e6 !important;
  pointer-events: none !important;
}

.sp-gallery-project:last-child {
  margin-bottom: 0 !important;
  padding-bottom: 130px !important;
}

.sp-gallery-project::after {
  top: 0 !important;
  bottom: 0 !important;
  height: 100% !important;
  background-color: #e6e6e6 !important;
}

@media (max-width: 980px) {
  .sp-tova-media-col,
  .sp-tova-credit-col,
  .sp-tova-content-col {
    padding-top: 36px !important;
    padding-bottom: 36px !important;
  }
  .sp-tova-editorial-section {
    padding-top: 48px !important;
    padding-bottom: 56px !important;
  }
  .sp-gallery-project {
    padding-top: 48px !important;
    padding-bottom: 56px !important;
  }
}

/* Collapse empty spacing left after removing Partners section */
.et_pb_section_6,
.et_pb_row_13 {
  display: none !important;
}
.et_pb_section_7.et_pb_section {
  padding-top: 0 !important;
  padding-bottom: 0 !important;
  margin-top: 0 !important;
  margin-bottom: 0 !important;
}
.et_pb_row_14.et_pb_row {
  padding-top: 0 !important;
  padding-bottom: 0 !important;
  width: 100% !important;
  max-width: 100% !important;
}

/* ==========================================================================
   INSTAGRAM REELS LOOPING SHOWCASE (@silverpine.group)
   ========================================================================== */
.sp-ig-reels-section {
  background-color: #f8f8f8 !important;
  border-top: 1px solid #e6e6e6 !important;
  padding: clamp(72px, 8.5vw, 118px) clamp(24px, 4vw, 56px) !important;
  width: 100% !important;
  box-sizing: border-box !important;
}

.sp-ig-reels-container {
  max-width: 1360px !important;
  margin: 0 auto !important;
  width: 100% !important;
}

.sp-ig-reels-head {
  display: flex !important;
  align-items: flex-end !important;
  justify-content: space-between !important;
  gap: 24px !important;
  margin-bottom: clamp(32px, 4vw, 52px) !important;
  flex-wrap: wrap !important;
}

.sp-ig-reels-eyebrow {
  display: block !important;
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 10.5px !important;
  font-weight: 500 !important;
  letter-spacing: 0.2em !important;
  text-transform: uppercase !important;
  color: #80837f !important;
  margin-bottom: 10px !important;
}

.sp-ig-reels-title {
  font-family: 'Ivy Mode', 'IvyMode-Light', Didot, 'Cinzel', Georgia, serif !important;
  font-size: clamp(32px, 3.5vw, 48px) !important;
  font-weight: 300 !important;
  line-height: 1.08 !important;
  letter-spacing: -0.015em !important;
  color: #2d2d2d !important;
  margin: 0 0 12px 0 !important;
}

.sp-ig-handle-link {
  display: inline-flex !important;
  align-items: center !important;
  gap: 8px !important;
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 11.5px !important;
  font-weight: 500 !important;
  letter-spacing: 0.16em !important;
  text-transform: uppercase !important;
  color: #555555 !important;
  text-decoration: none !important;
  transition: color 0.3s ease !important;
}
.sp-ig-handle-link:hover {
  color: #2d2d2d !important;
}
.sp-ig-handle-link .arr {
  font-size: 12px !important;
  transition: transform 0.3s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}
.sp-ig-handle-link:hover .arr {
  transform: translate(2px, -2px) !important;
}

.sp-ig-follow-btn {
  display: inline-flex !important;
  align-items: center !important;
  gap: 14px !important;
  min-width: 0 !important;
  padding: 8px 0 9px 0 !important;
  border-bottom: 1px solid rgba(45, 45, 45, 0.35) !important;
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.14em !important;
  text-transform: uppercase !important;
  color: #2d2d2d !important;
  text-decoration: none !important;
  position: relative !important;
}

.sp-ig-reels-grid {
  display: grid !important;
  grid-template-columns: repeat(4, 1fr) !important;
  gap: clamp(14px, 1.8vw, 24px) !important;
}

.sp-reel-card {
  position: relative !important;
  display: block !important;
  width: 100% !important;
  aspect-ratio: 9 / 16 !important;
  overflow: hidden !important;
  background-color: #2d2d2d !important;
  text-decoration: none !important;
  cursor: pointer !important;
}

.sp-reel-video {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  display: block !important;
  transition: transform 0.75s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-reel-card:hover .sp-reel-video {
  transform: scale(1.04) !important;
}

.sp-reel-scrim {
  position: absolute !important;
  inset: 0 !important;
  background: linear-gradient(180deg, rgba(20, 20, 20, 0.14) 0%, rgba(20, 20, 20, 0) 35%, rgba(20, 20, 20, 0.72) 100%) !important;
  pointer-events: none !important;
  z-index: 2 !important;
}

.sp-reel-badge {
  position: absolute !important;
  top: 14px !important;
  right: 14px !important;
  z-index: 3 !important;
  color: rgba(255, 255, 255, 0.9) !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  width: 30px !important;
  height: 30px !important;
  background: rgba(45, 45, 45, 0.36) !important;
  backdrop-filter: blur(8px) !important;
  -webkit-backdrop-filter: blur(8px) !important;
  transition: background-color 0.3s ease !important;
}

.sp-reel-card:hover .sp-reel-badge {
  background: rgba(45, 45, 45, 0.65) !important;
}

.sp-reel-caption {
  position: absolute !important;
  left: 18px !important;
  right: 18px !important;
  bottom: 18px !important;
  z-index: 3 !important;
  display: flex !important;
  flex-direction: column !important;
  gap: 4px !important;
}

.sp-reel-loc {
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 9.5px !important;
  font-weight: 500 !important;
  letter-spacing: 0.18em !important;
  text-transform: uppercase !important;
  color: rgba(255, 255, 255, 0.78) !important;
}

.sp-reel-name {
  font-family: 'Ivy Mode', 'IvyMode-Light', Didot, 'Cinzel', Georgia, serif !important;
  font-size: clamp(17px, 1.35vw, 21px) !important;
  font-weight: 300 !important;
  line-height: 1.2 !important;
  color: #ffffff !important;
}

@media (max-width: 1024px) {
  .sp-ig-reels-grid {
    grid-template-columns: repeat(2, 1fr) !important;
  }
}

@media (max-width: 640px) {
  .sp-ig-reels-grid {
    display: flex !important;
    overflow-x: auto !important;
    scroll-snap-type: x mandatory !important;
    gap: 14px !important;
    padding-bottom: 8px !important;
    -webkit-overflow-scrolling: touch !important;
  }
  .sp-reel-card {
    flex: 0 0 74vw !important;
    scroll-snap-align: start !important;
  }
}

/* ==========================================================================
   SPRINGS.ESTATE-STYLE OFF-SCREEN MENU (EXACT ANIMATIONS & TIMING)
   ========================================================================== */
body.sp-menu-locked {
  overflow: hidden !important;
}

/* Hide any cookie banner or third-party floating widget while menu is open */
body.sp-menu-locked .cmplz-cookiebanner,
body.sp-menu-locked #cookie-law-info-bar,
body.sp-menu-locked #wt-cli-cookie-banner,
body.sp-menu-locked [id*="cookie"],
body.sp-menu-locked [class*="cookie"] {
  opacity: 0 !important;
  visibility: hidden !important;
  pointer-events: none !important;
  display: none !important;
}

.sp-offscreen-menu {
  position: fixed !important;
  inset: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  z-index: 1000000000 !important;
  background-color: #2d2d2d !important;
  opacity: 0 !important;
  visibility: hidden !important;
  pointer-events: none !important;
  overflow: hidden !important;
  display: flex !important;
  flex-direction: column !important;
  transition: opacity 0.65s cubic-bezier(0.25, 0.74, 0.22, 0.99), visibility 0.65s !important;
}

.sp-offscreen-menu.is-open {
  opacity: 1 !important;
  visibility: visible !important;
  pointer-events: auto !important;
}

.sp-offscreen-menu:not(.is-open) {
  opacity: 0 !important;
  visibility: hidden !important;
  pointer-events: none !important;
}

.sp-offscreen-menu:not(.is-open) * {
  visibility: hidden !important;
  opacity: 0 !important;
}

/* Floating Top Bar */
.sp-menu-top-bar {
  position: absolute !important;
  top: 0 !important;
  left: 0 !important;
  width: 100% !important;
  z-index: 20 !important;
  display: flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  padding: 26px clamp(24px, 4vw, 56px) !important;
  box-sizing: border-box !important;
  pointer-events: none !important;
  opacity: 0 !important;
  transform: translateY(-10px) !important;
  transition: opacity 0.6s cubic-bezier(0.25, 0.74, 0.22, 0.99) 0.2s,
              transform 0.6s cubic-bezier(0.25, 0.74, 0.22, 0.99) 0.2s !important;
}

.sp-offscreen-menu.is-open .sp-menu-top-bar {
  opacity: 1 !important;
  transform: translateY(0) !important;
}

.sp-menu-top-bar > * {
  pointer-events: auto !important;
}

.sp-menu-close-btn {
  background: transparent !important;
  border: none !important;
  cursor: pointer !important;
  display: inline-flex !important;
  align-items: center !important;
  gap: 10px !important;
  color: #ffffff !important;
  padding: 8px 0 !important;
  transition: color 0.3s ease, transform 0.3s ease !important;
}

.sp-menu-close-btn:hover {
  color: rgba(255, 255, 255, 0.65) !important;
  transform: translateX(3px) !important;
}

.sp-menu-close-icon {
  width: 20px !important;
  height: 20px !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
}

.sp-menu-close-icon svg {
  width: 100% !important;
  height: 100% !important;
}

.sp-menu-close-label {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.18em !important;
  text-transform: uppercase !important;
}

.sp-menu-brand-logo {
  height: 32px !important;
  min-height: 32px !important;
  max-height: 32px !important;
  width: auto !important;
  max-width: none !important;
  filter: brightness(1.18) !important;
  display: block !important;
}

@media (max-width: 768px) {
  .sp-menu-top-bar {
    padding: 18px 20px !important;
  }
  .sp-menu-brand-logo {
    height: 24px !important;
    min-height: 24px !important;
    max-height: 24px !important;
  }
}

.sp-menu-top-contact {
  display: inline-flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  min-width: 170px !important;
  gap: 28px !important;
  color: #ffffff !important;
  text-decoration: none !important;
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.14em !important;
  text-transform: uppercase !important;
  padding: 8px 0 9px 0 !important;
  border: none !important;
  border-bottom: 1px solid rgba(255, 255, 255, 0.45) !important;
  border-radius: 0 !important;
  background: transparent !important;
  backdrop-filter: none !important;
  -webkit-backdrop-filter: none !important;
  transition: color 0.3s ease, border-color 0.3s ease !important;
}

.sp-menu-top-contact:hover {
  color: #ffffff !important;
  background-color: transparent !important;
  border-bottom-color: #ffffff !important;
}

/* Split View: Left List, Right Edge-to-Edge Full Screen Image */
.sp-menu-split {
  width: 100% !important;
  height: 100vh !important;
  display: flex !important;
  position: relative !important;
  overflow: hidden !important;
  box-sizing: border-box !important;
}

/* Left Column: List with Curtain & Stagger Reveal */
.sp-menu-list-col {
  width: 50% !important;
  height: 100% !important;
  display: flex !important;
  align-items: center !important;
  justify-content: flex-start !important;
  padding: 100px clamp(32px, 6vw, 100px) 40px !important;
  box-sizing: border-box !important;
  z-index: 5 !important;
  background-color: #2d2d2d !important;
  clip-path: polygon(0 0, 0 0, 0 100%, 0 100%) !important;
  transform: translateX(-4%) !important;
  opacity: 0 !important;
  transition: clip-path 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99),
              transform 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99),
              opacity 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-offscreen-menu.is-open .sp-menu-list-col {
  clip-path: polygon(0 0, 100% 0, 100% 100%, 0 100%) !important;
  transform: translateX(0) !important;
  opacity: 1 !important;
}

.sp-menu-nav {
  width: 100% !important;
  max-width: 520px !important;
}

.sp-menu-nav-list {
  list-style: none !important;
  padding: 0 !important;
  margin: 0 !important;
  display: flex !important;
  flex-direction: column !important;
  gap: 12px !important;
}

/* Staggered entrance of links */
.sp-menu-nav-item {
  position: relative !important;
  margin: 0 !important;
  padding: 0 !important;
  transform: translateY(22px) !important;
  opacity: 0 !important;
  transition: transform 0.75s cubic-bezier(0.25, 0.74, 0.22, 0.99),
              opacity 0.75s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-offscreen-menu.is-open .sp-menu-nav-item {
  transform: translateY(0) !important;
  opacity: 1 !important;
}

.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(1) { transition-delay: 0.10s !important; }
.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(2) { transition-delay: 0.16s !important; }
.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(3) { transition-delay: 0.22s !important; }
.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(4) { transition-delay: 0.28s !important; }
.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(5) { transition-delay: 0.34s !important; }
.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(6) { transition-delay: 0.40s !important; }
.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(7) { transition-delay: 0.46s !important; }

/* Springs hover dimming interaction */
.sp-menu-nav-list:hover .sp-menu-nav-link {
  opacity: 0.22 !important;
}

.sp-menu-nav-item:hover .sp-menu-nav-link {
  opacity: 1 !important;
  color: #ffffff !important;
  transform: translateX(8px) !important;
}

.sp-menu-nav-link {
  display: inline-block !important;
  font-family: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", Georgia, serif !important;
  font-size: clamp(22px, 2.2vw, 30px) !important;
  font-weight: 300 !important;
  letter-spacing: -0.01em !important;
  line-height: 1.12 !important;
  color: #f0f0f0 !important;
  text-decoration: none !important;
  padding: 4px 0 !important;
  opacity: 1 !important;
  transition: opacity 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99),
              color 0.25s ease,
              transform 0.3s cubic-bezier(0.2, 0, 0, 1) !important;
}

/* Right Column: Full-Bleed Top-to-Bottom Screen Image */
.sp-menu-images-col {
  width: 50% !important;
  height: 100vh !important;
  position: absolute !important;
  top: 0 !important;
  right: 0 !important;
  bottom: 0 !important;
  overflow: hidden !important;
  z-index: 4 !important;
  margin: 0 !important;
  padding: 0 !important;
  opacity: 0 !important;
  transform: translateX(4%) !important;
  transition: opacity 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99) 0.15s,
              transform 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99) 0.15s !important;
}

.sp-offscreen-menu.is-open .sp-menu-images-col {
  opacity: 1 !important;
  transform: translateX(0) !important;
}

/* Individual Image Panels (Springs imageClipIn mechanics) */
.sp-menu-img-item {
  position: absolute !important;
  inset: 0 !important;
  width: 100% !important;
  height: 100% !important;
  overflow: hidden !important;
  visibility: hidden !important;
  z-index: 1 !important;
  clip-path: polygon(0 100%, 100% 100%, 100% 100%, 0% 100%) !important;
}

.sp-menu-full-img {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  object-position: center !important;
  transform: scale(1.13) !important;
  will-change: transform, clip-path !important;
}

/* Active panel during and after imageClipIn */
.sp-menu-img-item.is-active {
  visibility: visible !important;
  z-index: 3 !important;
  clip-path: polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%) !important;
  transition: clip-path 0.75s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-menu-img-item.is-active .sp-menu-full-img {
  transform: scale(1.0) !important;
  transition: transform 0.75s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

/* Previous panel remains underneath smoothly until covered */
.sp-menu-img-item.was-active {
  visibility: visible !important;
  z-index: 2 !important;
  clip-path: polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%) !important;
}

.sp-menu-img-overlay {
  position: absolute !important;
  inset: 0 !important;
  background: linear-gradient(90deg, rgba(32, 32, 32, 0.35) 0%, rgba(32, 32, 32, 0.05) 50%, rgba(32, 32, 32, 0.2) 100%),
              linear-gradient(180deg, rgba(32, 32, 32, 0.25) 0%, transparent 40%, rgba(32, 32, 32, 0.35) 100%) !important;
  pointer-events: none !important;
}

@media (max-width: 960px) {
  .sp-menu-images-col {
    display: none !important;
  }
  .sp-menu-list-col {
    width: 100% !important;
    padding-top: 120px !important;
  }
  .sp-menu-nav-link {
    font-size: 26px !important;
  }
}

/* ==========================================================================
   ORIGINAL SILVERPINE WEBSITE FOOTER
   ========================================================================== */
.sp-original-footer {
  background-color: #2d2d2d !important;
  color: #d8d8d8 !important;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  padding: 80px 0 36px 0 !important;
  border-top: 1px solid rgba(255, 255, 255, 0.08) !important;
  position: relative !important;
  z-index: 10 !important;
}

.sp-original-footer .sp-footer-container {
  max-width: 1400px !important;
  margin: 0 auto !important;
  padding: 0 clamp(24px, 5vw, 60px) !important;
  box-sizing: border-box !important;
}

.sp-original-footer .sp-footer-grid {
  display: grid !important;
  grid-template-columns: 2fr 1fr 1fr 1.5fr !important;
  gap: clamp(24px, 4vw, 60px) !important;
  padding-bottom: 60px !important;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08) !important;
}

.sp-footer-brand-col {
  display: flex !important;
  flex-direction: column !important;
  align-items: flex-start !important;
  gap: 24px !important;
}

.sp-footer-logo-img {
  width: 210px !important;
  height: auto !important;
  display: block !important;
  filter: brightness(1.2) !important;
}

.sp-footer-brand-desc {
  font-size: 14px !important;
  line-height: 1.7 !important;
  color: #b8b8b8 !important;
  max-width: 320px !important;
  margin: 0 !important;
}

.sp-footer-social-row {
  display: flex !important;
  gap: 12px !important;
}

.sp-footer-social-link {
  width: 40px !important;
  height: 40px !important;
  border-radius: 50% !important;
  border: 1px solid rgba(255, 255, 255, 0.15) !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  color: #f0f0f0 !important;
  text-decoration: none !important;
  transition: all 0.3s ease !important;
}

.sp-footer-social-link:hover {
  background-color: #ffffff !important;
  border-color: #ffffff !important;
  color: #2d2d2d !important;
  transform: translateY(-2px) !important;
}

.sp-footer-col h3 {
  font-family: "Ivy Mode", "IvyMode-Light", Didot, Georgia, serif !important;
  font-size: 14px !important;
  font-weight: 400 !important;
  letter-spacing: 0.16em !important;
  text-transform: uppercase !important;
  color: #ffffff !important;
  margin: 0 0 24px 0 !important;
}

.sp-footer-nav-list {
  list-style: none !important;
  padding: 0 !important;
  margin: 0 !important;
  display: flex !important;
  flex-direction: column !important;
  gap: 12px !important;
}

.sp-footer-nav-list a {
  font-size: 14px !important;
  color: #cccccc !important;
  text-decoration: none !important;
  transition: color 0.25s ease, transform 0.25s ease !important;
  display: inline-block !important;
}

.sp-footer-nav-list a:hover {
  color: #ffffff !important;
  transform: translateX(4px) !important;
}

.sp-footer-address-block p {
  font-size: 14px !important;
  line-height: 1.7 !important;
  color: #cccccc !important;
  margin: 0 0 16px 0 !important;
}

.sp-footer-address-block a {
  color: #cccccc !important;
  text-decoration: none !important;
  transition: color 0.25s ease !important;
}

.sp-footer-address-block a:hover {
  color: #ffffff !important;
}

.sp-footer-bottom-bar {
  display: flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  padding-top: 32px !important;
  font-size: 13px !important;
  color: #9a9a9a !important;
}

.sp-footer-bottom-bar a {
  color: #b8b8b8 !important;
  text-decoration: none !important;
  transition: color 0.25s ease !important;
}

.sp-footer-bottom-bar a:hover {
  color: #ffffff !important;
}

.sp-footer-legal-links {
  display: flex !important;
  gap: 24px !important;
}

@media (max-width: 900px) {
  .sp-original-footer .sp-footer-grid {
    grid-template-columns: 1fr 1fr !important;
  }
}

@media (max-width: 600px) {
  .sp-original-footer .sp-footer-grid {
    grid-template-columns: 1fr !important;
    gap: 36px !important;
  }
  .sp-footer-bottom-bar {
    flex-direction: column !important;
    gap: 16px !important;
    text-align: center !important;
  }
}
</style>

<script id="sp-v3-menu-script">
document.addEventListener('DOMContentLoaded', function () {
  const menuModal = document.getElementById('sp-offscreen-menu');
  const closeBtn = document.getElementById('sp-menu-close-btn');
  const toggleBtns = document.querySelectorAll('.sp-menu-toggle, .menu-toggle, .menu-icon, .et_pb_code_0_tb_header');
  const navItems = document.querySelectorAll('.sp-menu-nav-item');
  const imgItems = document.querySelectorAll('.sp-menu-img-item');

  if (!menuModal) return;

  function openMenu() {
    menuModal.style.display = 'flex';
    void menuModal.offsetHeight; // Force reflow
    requestAnimationFrame(function () {
      menuModal.classList.add('is-open');
      menuModal.setAttribute('aria-hidden', 'false');
      document.body.classList.add('sp-menu-locked');
    });
  }

  function closeMenu() {
    menuModal.classList.remove('is-open');
    menuModal.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('sp-menu-locked');
    setTimeout(function () {
      if (!menuModal.classList.contains('is-open')) {
        menuModal.style.display = 'none';
      }
    }, 700);
  }

  toggleBtns.forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      e.stopPropagation();
      openMenu();
    });
  });

  if (closeBtn) {
    closeBtn.addEventListener('click', function (e) {
      e.preventDefault();
      closeMenu();
    });
  }

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && menuModal.classList.contains('is-open')) {
      closeMenu();
    }
  });

  // Springs.estate Exact Hover Image Animation (imageClipIn: bottom-up reveal + scale 1.13 to 1.0)
  let currentIndex = 0;
  navItems.forEach(function (item) {
    item.addEventListener('mouseenter', function () {
      const newIdx = parseInt(this.getAttribute('data-index'), 10);
      if (newIdx === currentIndex) return;

      navItems.forEach(function (it) { it.classList.remove('is-active'); });
      this.classList.add('is-active');

      const prevPanel = imgItems[currentIndex];
      const nextPanel = imgItems[newIdx];

      imgItems.forEach(function(p) { p.classList.remove('was-active'); });
      if (prevPanel) {
        prevPanel.classList.remove('is-active');
        prevPanel.classList.add('was-active');
      }

      if (nextPanel) {
        nextPanel.style.transition = 'none';
        nextPanel.style.clipPath = 'polygon(0 100%, 100% 100%, 100% 100%, 0% 100%)';
        const img = nextPanel.querySelector('.sp-menu-full-img');
        if (img) {
          img.style.transition = 'none';
          img.style.transform = 'scale(1.13)';
        }

        void nextPanel.offsetHeight; // Force reflow

        nextPanel.style.transition = '';
        nextPanel.style.clipPath = '';
        if (img) {
          img.style.transition = '';
          img.style.transform = '';
        }
        nextPanel.classList.add('is-active');
      }

      currentIndex = newIdx;
    });
  });
});
</script>
"""

html = html.replace('</body>', '<style id="sp-springs-header-styles">' + SPRINGS_HEADER_CSS + '</style>\n' + styles_and_scripts + '\n' + SPRINGS_HEADER_JS + '\n</body>')


# Ensure Tova About Us & Instagram buttons have exact [Explore Domaine de Bellevue] arrow span
html = html.replace('<a href="about-us.html" class="sp-tova-btn">About Us</a>', '<a href="about-us.html" class="sp-tova-btn"><span>About Us</span><span class="arr">&#8599;</span></a>')
html = re.sub(
    r'(<a[^>]*class="sp-insta-cta-btn"[^>]*>)(.*?)(</a>)',
    lambda m: m.group(1) + '<span>' + re.sub(r'<svg.*?</svg>', '', m.group(2), flags=re.DOTALL).strip() + '</span><span class="arr">&#8599;</span>' + m.group(3) if 'class="arr"' not in m.group(2) else m.group(0),
    html,
    flags=re.DOTALL
)


# Remove the old unboxed .sp-tova-editorial-top block cleanly (no duplicate Dream Process banner)
m_tova_top = re.search(r'<div class="sp-tova-editorial-top">.*?</div>\s*</div>', html, re.DOTALL)
if m_tova_top:
    html = html[:m_tova_top.start()] + html[m_tova_top.end():]

html = html.replace('<span class="arr">&#8599;</span>', '<span class="arr">&#8599;</span>')
html = html.replace('<span class="arr">&#8599;</span>', '<span class="arr">&#8599;</span>')

# Remove Partners section (et_pb_section_6 empty spacer + et_pb_row_13 Partners logos/text)
html = re.sub(r'<div class="et_pb_section_6 et_pb_section.*?</div></div></div>(?=<div class="et_pb_section_7)', '', html, flags=re.DOTALL)
html = re.sub(r'<div class="et_pb_row_13 et_pb_row.*?(?=<div class="et_pb_row_14)', '', html, flags=re.DOTALL)

# Remove Home project feature bullet lists for both Domaine de Bellevue and Villas du Vallon
html = re.sub(r'<ul class="sp-feature-list">.*?</ul>', '', html, flags=re.DOTALL)

# Inject pure-white word-by-word scroll reveal statement directly beneath Home Hero
home_scroll_quote_html = """
<!-- HOME WORD-BY-WORD SCROLL REVEAL STATEMENT (MATCHING ABOUT US EFFECT) -->
<section class="sp-home-scroll-quote" id="spHomeScrollStatement">
  <div class="sp-home-scroll-sticky">
    <div class="sp-home-scroll-inner">
      <p class="sp-home-scroll-text" id="spHomeScrollQuoteText">
        Our family-owned company, based in Nidwalden, brings a personal approach to real estate development, guided by innovation, precision, and an understanding of lifestyle.
      </p>
    </div>
  </div>
</section>
"""
html = html.replace('<div id="sp-showcase-anchor"></div>', '<div id="sp-showcase-anchor"></div>\n' + home_scroll_quote_html, 1)

home_scroll_quote_js = """
<script id="sp-home-scroll-quote-js">
document.addEventListener('DOMContentLoaded', function () {
  var sec = document.getElementById('spHomeScrollStatement');
  var el = document.getElementById('spHomeScrollQuoteText');
  if (!sec || !el) return;

  var words = el.textContent.trim().split(/\\s+/);
  el.innerHTML = words.map(function (w) {
    return '<span class="sp-home-scroll-word">' + w + '</span>';
  }).join(' ');
  var spans = el.querySelectorAll('.sp-home-scroll-word');
  var total = spans.length;

  function updateHomeQuote() {
    var rect = sec.getBoundingClientRect();
    var vh = window.innerHeight || 900;
    var startY = vh * 0.88;
    var endY = vh * 0.28;
    var progress = (startY - rect.top) / (startY - endY);

    progress = Math.min(1, Math.max(0, progress));
    var cursor = progress * (total + 2);

    spans.forEach(function (span, idx) {
      var local = Math.min(1, Math.max(0, (cursor - idx) / 1.8));
      var alpha = (0.14 + local * 0.86).toFixed(3);
      span.style.color = 'rgba(45, 45, 45, ' + alpha + ')';
    });
  }

  var showcaseWrap = document.querySelector('.sp-showcase-image-wrap');
  var showcaseImg = document.querySelector('.sp-showcase-image');

  function updateShowcaseExpand() {
    if (!showcaseWrap) return;
    var rect = showcaseWrap.getBoundingClientRect();
    var vh = window.innerHeight || 900;
    var startY = vh * 0.92;
    var endY = vh * 0.16;
    var p = (startY - rect.top) / (startY - endY);
    p = Math.min(1, Math.max(0, p));
    // Smooth ease-out curve
    var eased = 1 - Math.pow(1 - p, 2);
    var baseInset = window.innerWidth <= 768 ? 4 : (window.innerWidth <= 980 ? 6 : 10);
    var currentInset = (baseInset * (1 - eased)).toFixed(3);
    showcaseWrap.style.clipPath = 'inset(0 ' + currentInset + '% 0 ' + currentInset + '%)';
    if (showcaseImg) {
      var sc = (1 + eased * 0.08).toFixed(4);
      showcaseImg.style.transform = 'scale(' + sc + ')';
    }
  }

  function onScrollUpdate() {
    updateHomeQuote();
    updateShowcaseExpand();
  }

  window.addEventListener('scroll', onScrollUpdate, { passive: true });
  window.addEventListener('resize', onScrollUpdate, { passive: true });
  onScrollUpdate();

  // Instagram Reels looping playback controller (plays smoothly in viewport, pauses off-screen)
  var reelVideos = document.querySelectorAll('.sp-reel-video');
  if (reelVideos.length && 'IntersectionObserver' in window) {
    var reelIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var vid = entry.target;
        if (entry.isIntersecting) {
          vid.muted = true;
          var p = vid.play();
          if (p && typeof p.catch === 'function') p.catch(function () {});
        } else {
          vid.pause();
        }
      });
    }, { threshold: 0.15 });
    reelVideos.forEach(function (v) { reelIO.observe(v); });
  }
});
</script>
"""
html = html.replace('</body>', home_scroll_quote_js + '\n</body>')

# Switch Total Clarity narrative paragraph to the requested personal, transparent, efficient copy
html = html.replace(
    'From initial architectural vision and land acquisition to precision craftsmanship and handover, we manage every facet of development with meticulous attention to detail and unwavering Swiss standards.',
    'We believe building your dream home should be as rewarding as living in it. Our process is personal, transparent, and efficient.'
)

# Unify legacy warm beige backgrounds to authentic silverpine.ch light grey (#f8f8f8) & cool neutral hairlines
for _old, _new in [
    ("#f7f6f2", "#f8f8f8"), ("#faf8f5", "#f8f8f8"), ("#f6f4ee", "#f8f8f8"),
    ("#f9f4ee", "#f8f8f8"), ("#f5f4f0", "#f8f8f8"), ("#f7f5f0", "#f8f8f8"),
    ("#dedbce", "#e6e6e6"), ("#ded9d0", "#e6e6e6"), ("#eeece6", "#e6e6e6"),
    ("#ebe8e2", "#f0f0f0"), ("#4b4944", "#555555"), ("#8a847b", "#80837f"),
]:
    html = html.replace(_old, _new).replace(_old.upper(), _new)

# Remove any remaining inline gold/orange hex accents
html = html.replace('#dfc888', '#ffffff')
html = html.replace('#DFC888', '#ffffff')

# Refined Preloader: graceful Swiss reveal (~1.15s) -> architectural upward curtain swipe + staggered Hero entrance
refined_preloader_block = """<style id="silverpine-custom-preloader-css">
  #silverpine-custom-preloader {
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 100vw !important;
    height: 100vh !important;
    z-index: 999999999 !important;
    background: linear-gradient(180deg, #ffffff 0%, #f8f8f8 100%) !important;
    border-bottom: 1px solid #e6e6e6 !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    transform: translateY(0%) !important;
    will-change: transform !important;
    transition: transform 0.88s cubic-bezier(0.76, 0, 0.24, 1) !important;
    pointer-events: all;
  }

  #silverpine-custom-preloader .sp-wrapper {
    transition: opacity 0.42s ease, transform 0.55s cubic-bezier(0.22, 1, 0.36, 1) !important;
  }

  #silverpine-custom-preloader.sp-dismiss {
    transform: translateY(-104%) !important;
    pointer-events: none !important;
  }

  #silverpine-custom-preloader.sp-dismiss .sp-wrapper {
    opacity: 0 !important;
    transform: translateY(-22px) scale(0.98) !important;
  }

  /* Choreographed Gradual Home Hero Entrance (triggered as curtain lifts) */
  body:not(.sp-hero-ready) .sp-springs-hero-video {
    transform: scale(1.09) !important;
  }
  body.sp-hero-ready .sp-springs-hero-video {
    transform: scale(1.01) !important;
    transition: transform 1.75s cubic-bezier(0.22, 1, 0.36, 1) !important;
  }

  body:not(.sp-hero-ready) #spSpringsHeader {
    opacity: 0 !important;
    transform: translateY(-12px) !important;
  }
  body.sp-hero-ready #spSpringsHeader {
    opacity: 1 !important;
    transform: translateY(0) !important;
    transition: opacity 0.85s cubic-bezier(0.22, 1, 0.36, 1) 0.16s,
                transform 0.9s cubic-bezier(0.22, 1, 0.36, 1) 0.16s,
                color 0.45s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
  }

  body:not(.sp-hero-ready) .sp-springs-hero-desc {
    opacity: 0 !important;
    transform: translateY(24px) !important;
  }
  body.sp-hero-ready .sp-springs-hero-desc {
    opacity: 1 !important;
    transform: translateY(0) !important;
    transition: opacity 0.95s cubic-bezier(0.22, 1, 0.36, 1) 0.28s,
                transform 1.05s cubic-bezier(0.22, 1, 0.36, 1) 0.28s !important;
  }

  body:not(.sp-hero-ready) .sp-springs-hero-links {
    opacity: 0 !important;
    transform: translateY(20px) !important;
  }
  body.sp-hero-ready .sp-springs-hero-links {
    opacity: 1 !important;
    transform: translateY(0) !important;
    transition: opacity 0.9s cubic-bezier(0.22, 1, 0.36, 1) 0.44s,
                transform 1.0s cubic-bezier(0.22, 1, 0.36, 1) 0.44s !important;
  }

  body:not(.sp-hero-ready) .sp-springs-hero-heading {
    opacity: 0 !important;
    transform: translateY(32px) !important;
  }
  body.sp-hero-ready .sp-springs-hero-heading {
    opacity: 1 !important;
    transform: translateY(0) !important;
    transition: opacity 1.05s cubic-bezier(0.22, 1, 0.36, 1) 0.52s,
                transform 1.15s cubic-bezier(0.22, 1, 0.36, 1) 0.52s !important;
  }

  body:not(.sp-hero-ready) .sp-springs-hero-scroll-btn {
    opacity: 0 !important;
    transform: translateY(14px) !important;
  }
  body.sp-hero-ready .sp-springs-hero-scroll-btn {
    opacity: 1 !important;
    transform: translateY(0) !important;
    transition: opacity 0.85s cubic-bezier(0.22, 1, 0.36, 1) 0.72s,
                transform 0.95s cubic-bezier(0.22, 1, 0.36, 1) 0.72s !important;
  }

  @media (prefers-reduced-motion: reduce) {
    body:not(.sp-hero-ready) .sp-springs-hero-desc,
    body:not(.sp-hero-ready) .sp-springs-hero-links,
    body:not(.sp-hero-ready) .sp-springs-hero-heading,
    body:not(.sp-hero-ready) .sp-springs-hero-scroll-btn,
    body:not(.sp-hero-ready) #spSpringsHeader {
      opacity: 1 !important;
      transform: none !important;
    }
  }

  .sp-wrapper {
    position: relative;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    width: 360px;
    max-width: 86vw;
  }

  .sp-svg-frame {
    width: 100%;
    height: auto;
    overflow: visible;
    filter: drop-shadow(0 4px 14px rgba(0, 0, 0, 0.04));
  }

  #sp-trees-group {
    transform: translateX(140.86px);
    animation: spSlideEmblem 0.48s cubic-bezier(0.16, 1, 0.3, 1) 0.34s forwards;
  }

  @keyframes spSlideEmblem {
    0% { transform: translateX(140.86px); }
    100% { transform: translateX(0px); }
  }

  .sp-tree {
    opacity: 0;
    fill: #2d2d2d;
    transform-origin: center;
    animation-duration: 0.36s;
    animation-timing-function: cubic-bezier(0.16, 1, 0.3, 1);
    animation-fill-mode: forwards;
  }

  .tree-top    { animation-name: spTreeIn; animation-delay: 0.06s; }
  .tree-left   { animation-name: spTreeIn; animation-delay: 0.12s; }
  .tree-right  { animation-name: spTreeIn; animation-delay: 0.18s; }
  .tree-bottom { animation-name: spTreeIn; animation-delay: 0.24s; }

  @keyframes spTreeIn {
    0%   { opacity: 0; transform: translateY(4px) scale(0.9); filter: blur(1.5px); }
    100% { opacity: 1; transform: translateY(0) scale(1); filter: blur(0); }
  }

  .sp-letter {
    opacity: 0;
    fill: #2d2d2d;
    transform-origin: center;
    animation: spLetterIn 0.38s cubic-bezier(0.16, 1, 0.3, 1) forwards;
  }

  .let-s  { animation-delay: 0.38s; }
  .let-i1 { animation-delay: 0.42s; }
  .let-l  { animation-delay: 0.46s; }
  .let-v  { animation-delay: 0.50s; }
  .let-e1 { animation-delay: 0.54s; }
  .let-r  { animation-delay: 0.58s; }
  .let-p  { animation-delay: 0.62s; }
  .let-i2 { animation-delay: 0.66s; }
  .let-n  { animation-delay: 0.70s; }
  .let-e2 { animation-delay: 0.74s; }

  @keyframes spLetterIn {
    0%   { opacity: 0; transform: translateX(-8px); filter: blur(1.5px); }
    100% { opacity: 1; transform: translateX(0); filter: blur(0); }
  }
</style>

<script id="silverpine-custom-preloader-js">
(function() {
  var startTime = Date.now();
  var minDuration = 1150;

  // If arriving via internal page swipe transition, let the page curtain handle reveal immediately
  var fromInternalSwipe = false;
  try { fromInternalSwipe = sessionStorage.getItem('sp_page_swipe') === '1'; } catch (e) {}

  if (fromInternalSwipe) {
    var pre = document.getElementById('silverpine-custom-preloader');
    if (pre && pre.parentNode) pre.parentNode.removeChild(pre);
    return;
  }

  function dismissPreloader() {
    var preloader = document.getElementById('silverpine-custom-preloader');
    if (!preloader || preloader.dataset.dismissed) return;
    preloader.dataset.dismissed = '1';

    var elapsed = Date.now() - startTime;
    var remaining = Math.max(0, minDuration - elapsed);

    setTimeout(function() {
      preloader.classList.add('sp-dismiss');
      document.body.classList.add('sp-hero-ready');
      setTimeout(function() {
        if (preloader.parentNode) {
          preloader.parentNode.removeChild(preloader);
        }
      }, 940);
    }, remaining);
  }

  if (document.readyState === 'complete') {
    dismissPreloader();
  } else {
    window.addEventListener('load', dismissPreloader);
  }

  setTimeout(dismissPreloader, 2600);
})();
</script>"""

html = re.sub(
    r'<style id="silverpine-custom-preloader-css">.*?</script>',
    refined_preloader_block,
    html,
    count=1,
    flags=re.DOTALL
)

html = html.replace('<span class="arr">→</span>', '<span class="arr">&#8599;</span>')
html = html.replace('<span class="arr">&rarr;</span>', '<span class="arr">&#8599;</span>')
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("SUCCESS: index.html rebuilt with full-bleed top-to-bottom image and without mouse effect!")
