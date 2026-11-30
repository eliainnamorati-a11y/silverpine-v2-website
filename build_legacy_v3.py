import re
import os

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

# Remove fluid-cursor canvas and scripts completely
html = re.sub(r'<canvas[^>]*fluid-cur[^>]*>.*?</canvas>|<canvas[^>]*fluid-cur[^>]*>', '', html)
html = re.sub(r'<script[^>]*fluid-cursor\.js[^>]*></script>', '', html)

# -------------------------------------------------------------------------
# 2. Hero Section: Cinematic Video Background
# -------------------------------------------------------------------------
hero_video_html = """
<section class="sp-hero-video-section" id="sp-hero-section">
  <div class="sp-hero-video-media-wrap">
    <video autoplay muted loop playsinline poster="assets/images/silverpine-s1.webp" class="sp-hero-video-element" preload="auto">
      <source src="assets/images/domaine-de-bellevue-project.mp4" type="video/mp4">
    </video>
    <div class="sp-hero-video-gradient"></div>
  </div>
  
  <div class="sp-hero-video-content-wrap">
    <div class="sp-hero-video-inner">
      <div class="sp-hero-eyebrow">SWISS LUXURY DEVELOPMENTS</div>
      <h1 class="sp-hero-title">Building quality.<br />Designing life.</h1>
      <p class="sp-hero-sub">We are a real estate developer in Switzerland, creating homes defined by quality, design, and a thoughtful approach to modern living.</p>
      
      <div class="sp-hero-btn-group">
        <a href="our-projects.html" class="sp-hero-btn-primary">
          <span>OUR PROJECTS</span>
          <svg viewBox="0 0 16 16" fill="none" class="sp-hero-btn-icon" width="14" height="14">
            <path d="M3 8h10M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </a>
        <a href="about-us.html" class="sp-hero-btn-secondary">
          <span>ABOUT US</span>
        </a>
      </div>
    </div>
    
    <!-- Editorial Scroll Prompt -->
    <a href="#sp-showcase-anchor" class="sp-hero-scroll-prompt" aria-label="Scroll to explore">
      <span class="sp-hero-scroll-label">EXPLORE</span>
      <div class="sp-hero-scroll-track">
        <div class="sp-hero-scroll-thumb"></div>
      </div>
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
<div id="sp-offscreen-menu" class="sp-offscreen-menu" aria-hidden="true" role="dialog" aria-label="Navigation Menu">
  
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
      <a href="contact-us.html" class="sp-menu-top-contact">
        <span>GET IN TOUCH</span>
        <svg width="11" height="11" viewBox="0 0 12 12" fill="none">
          <path d="M1 11L11 1M11 1H3M11 1V9" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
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
            <a href="domaine-de-bellevue.html" class="sp-menu-nav-link">Domaine de Bellevue</a>
          </li>
          <li class="sp-menu-nav-item" data-index="4">
            <a href="villas-de-vallon.html" class="sp-menu-nav-link">Villas du Vallon</a>
          </li>
          <li class="sp-menu-nav-item" data-index="5">
            <a href="land-acquisition.html" class="sp-menu-nav-link">Land Acquisition</a>
          </li>
          <li class="sp-menu-nav-item" data-index="6">
            <a href="contact-us.html" class="sp-menu-nav-link">Contact Us</a>
          </li>
        </ul>
      </nav>
    </div>

    <!-- Right Column: Edge-to-Edge Full Screen Height Image (Top to Bottom of Full Screen) -->
    <div class="sp-menu-images-col" id="sp-menu-images-col">
      
      <!-- Slide 0: Home -->
      <div class="sp-menu-img-item is-active" data-index="0">
        <img src="assets/images/silverpine-s1.webp" alt="Silverpine Architecture" class="sp-menu-full-img" />
        <div class="sp-menu-img-overlay"></div>
      </div>
      
      <!-- Slide 1: About Us -->
      <div class="sp-menu-img-item" data-index="1">
        <img src="assets/images/magnifics_upscale-precision-p1GO1YLVVBpwkkdBRaOV-WhatsApp-Image-2026-01-15-at-19.52.58-2-1-scaled.png" alt="Stefan Meister Silverpine" class="sp-menu-full-img" />
        <div class="sp-menu-img-overlay"></div>
      </div>
      
      <!-- Slide 2: Our Projects -->
      <div class="sp-menu-img-item" data-index="2">
        <img src="assets/images/domaine-project-view.webp" alt="Swiss Portfolio" class="sp-menu-full-img" />
        <div class="sp-menu-img-overlay"></div>
      </div>
      
      <!-- Slide 3: Domaine de Bellevue -->
      <div class="sp-menu-img-item" data-index="3">
        <img src="assets/images/Domaine-de-Bellevue-Project.webp" alt="Domaine de Bellevue" class="sp-menu-full-img" />
        <div class="sp-menu-img-overlay"></div>
      </div>
      
      <!-- Slide 4: Villas du Vallon -->
      <div class="sp-menu-img-item" data-index="4">
        <img src="assets/images/Villas-de-Vallon-project.webp" alt="Villas du Vallon" class="sp-menu-full-img" />
        <div class="sp-menu-img-overlay"></div>
      </div>
      
      <!-- Slide 5: Land Acquisition -->
      <div class="sp-menu-img-item" data-index="5">
        <img src="assets/images/carousel-house-04.jpg" alt="Land Acquisition Switzerland" class="sp-menu-full-img" />
        <div class="sp-menu-img-overlay"></div>
      </div>
      
      <!-- Slide 6: Contact Us -->
      <div class="sp-menu-img-item" data-index="6">
        <img src="assets/images/contact-gallery.webp" alt="Silverpine Headquarters" class="sp-menu-full-img" />
        <div class="sp-menu-img-overlay"></div>
      </div>
      
    </div>

  </div>
</div>
"""

m_menu = re.search(r'(<div class=\"et_pb_section_1_tb_header et_pb_section.*?)(</header>)', html, re.DOTALL)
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

m_foot = re.search(r'(<footer class=\"et-l et-l--footer sp-lenval-footer\".*?</footer>)', html, re.DOTALL)
if m_foot:
    html = html[:m_foot.start(1)] + original_footer_html + html[m_foot.end(1):]

# -------------------------------------------------------------------------
# 5. Inject CSS & JS for Video Hero, Springs Menu & Original Footer
#    (NO weird mouse effects, NO parallax lag, 100% full-bleed height image)
# -------------------------------------------------------------------------
styles_and_scripts = """
<style id="sp-v3-custom-styles">
/* ==========================================================================
   SILVERPINE CINEMATIC HERO VIDEO BACKGROUND
   ========================================================================== */

/* ==========================================================================
   SHOWCASE IMAGE: ALIGNED WITH TEXT WIDTH (NOT FULL BLEED)
   ========================================================================== */
.sp-showcase-image-row {
  max-width: 1360px !important;
  margin: 0 auto 70px !important;
  padding: 0 48px !important;
  box-sizing: border-box !important;
  width: 100% !important;
}

.sp-showcase-image-wrap {
  width: 100% !important;
  height: clamp(280px, 30vw, 420px) !important;
  overflow: hidden !important;
  border-radius: 3px !important;
  box-shadow: 0 14px 36px rgba(0, 0, 0, 0.06) !important;
  position: relative !important;
}

.sp-showcase-image {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  object-position: center !important;
  display: block !important;
  transition: transform 0.8s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.sp-showcase-image-wrap:hover .sp-showcase-image {
  transform: scale(1.02) !important;
}

@media (max-width: 768px) {
  .sp-showcase-image-row {
    padding: 0 24px !important;
    margin-bottom: 40px !important;
  }
  .sp-showcase-image-wrap {
    height: 260px !important;
  }
}

.sp-hero-video-section {
  position: relative !important;
  width: 100% !important;
  height: 100vh !important;
  min-height: 720px !important;
  margin: 0 !important;
  padding: 0 !important;
  overflow: hidden !important;
  background-color: #121316 !important;
  display: flex !important;
  align-items: flex-end !important;
  box-sizing: border-box !important;
}

.sp-hero-video-media-wrap {
  position: absolute !important;
  inset: 0 !important;
  width: 100% !important;
  height: 100% !important;
  z-index: 1 !important;
  overflow: hidden !important;
}

.sp-hero-video-element {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  object-position: center !important;
  transform: scale(1.02) !important;
}

.sp-hero-video-gradient {
  position: absolute !important;
  inset: 0 !important;
  background: linear-gradient(180deg, rgba(18, 19, 22, 0.45) 0%, rgba(18, 19, 22, 0.15) 40%, rgba(18, 19, 22, 0.72) 100%) !important;
  z-index: 2 !important;
  pointer-events: none !important;
}

.sp-hero-video-content-wrap {
  position: relative !important;
  z-index: 3 !important;
  width: 100% !important;
  max-width: 1440px !important;
  margin: 0 auto !important;
  padding: 0 clamp(24px, 5vw, 70px) clamp(40px, 6vh, 80px) !important;
  display: flex !important;
  justify-content: space-between !important;
  align-items: flex-end !important;
  box-sizing: border-box !important;
}

.sp-hero-video-inner {
  max-width: 720px !important;
}

.sp-hero-eyebrow {
  display: inline-block !important;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11px !important;
  font-weight: 600 !important;
  letter-spacing: 0.24em !important;
  text-transform: uppercase !important;
  color: #c5a059 !important;
  margin-bottom: 16px !important;
}

.sp-hero-title {
  font-family: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", "Playfair Display", Georgia, serif !important;
  font-size: clamp(38px, 5.5vw, 74px) !important;
  font-weight: 300 !important;
  line-height: 1.1 !important;
  letter-spacing: -0.015em !important;
  color: #ffffff !important;
  margin: 0 0 22px 0 !important;
  text-shadow: 0 2px 24px rgba(0, 0, 0, 0.35) !important;
}

.sp-hero-sub {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: clamp(15px, 1.35vw, 18px) !important;
  font-weight: 300 !important;
  line-height: 1.65 !important;
  color: rgba(247, 246, 244, 0.9) !important;
  max-width: 580px !important;
  margin: 0 0 32px 0 !important;
  text-shadow: 0 1px 12px rgba(0, 0, 0, 0.4) !important;
}

.sp-hero-btn-group {
  display: flex !important;
  align-items: center !important;
  gap: 16px !important;
  flex-wrap: wrap !important;
}

.sp-hero-btn-primary {
  display: inline-flex !important;
  align-items: center !important;
  gap: 12px !important;
  background-color: #ffffff !important;
  color: #17181c !important;
  padding: 14px 28px !important;
  border-radius: 2px !important;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11px !important;
  font-weight: 600 !important;
  letter-spacing: 0.16em !important;
  text-transform: uppercase !important;
  text-decoration: none !important;
  transition: all 0.3s cubic-bezier(0.2, 0, 0, 1) !important;
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.25) !important;
}

.sp-hero-btn-primary:hover {
  background-color: #c5a059 !important;
  color: #ffffff !important;
  transform: translateY(-2px) !important;
  box-shadow: 0 10px 25px rgba(197, 160, 89, 0.35) !important;
}

.sp-hero-btn-secondary {
  display: inline-flex !important;
  align-items: center !important;
  background-color: rgba(255, 255, 255, 0.08) !important;
  color: #ffffff !important;
  backdrop-filter: blur(8px) !important;
  -webkit-backdrop-filter: blur(8px) !important;
  padding: 14px 26px !important;
  border: 1px solid rgba(255, 255, 255, 0.25) !important;
  border-radius: 2px !important;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.16em !important;
  text-transform: uppercase !important;
  text-decoration: none !important;
  transition: all 0.3s ease !important;
}

.sp-hero-btn-secondary:hover {
  background-color: rgba(255, 255, 255, 0.2) !important;
  border-color: rgba(255, 255, 255, 0.6) !important;
  transform: translateY(-2px) !important;
}

.sp-hero-scroll-prompt {
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  gap: 12px !important;
  text-decoration: none !important;
  color: rgba(255, 255, 255, 0.65) !important;
  transition: color 0.3s ease !important;
}

.sp-hero-scroll-prompt:hover {
  color: #ffffff !important;
}

.sp-hero-scroll-label {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 10px !important;
  letter-spacing: 0.24em !important;
  text-transform: uppercase !important;
  writing-mode: vertical-lr !important;
}

.sp-hero-scroll-track {
  width: 1px !important;
  height: 48px !important;
  background-color: rgba(255, 255, 255, 0.25) !important;
  position: relative !important;
  overflow: hidden !important;
}

.sp-hero-scroll-thumb {
  position: absolute !important;
  top: 0 !important;
  left: 0 !important;
  width: 100% !important;
  height: 50% !important;
  background-color: #c5a059 !important;
  animation: spHeroScrollPulse 2s cubic-bezier(0.65, 0, 0.35, 1) infinite !important;
}

@keyframes spHeroScrollPulse {
  0% { transform: translateY(-100%); }
  50% { transform: translateY(100%); }
  100% { transform: translateY(200%); }
}

@media (max-width: 768px) {
  .sp-hero-scroll-prompt {
    display: none !important;
  }
  .sp-hero-video-section {
    min-height: 100vh !important;
    padding-top: 100px !important;
  }
}

/* ==========================================================================
   SPRINGS.ESTATE-STYLE OFF-SCREEN MENU (FULL SCREEN BLEED, NO NUMBERS, CLEAN)
   ========================================================================== */
body.sp-menu-locked {
  overflow: hidden !important;
}

.sp-offscreen-menu:not(.is-open) {
  display: none !important;
  visibility: hidden !important;
  opacity: 0 !important;
  pointer-events: none !important;
}

.sp-offscreen-menu {
  position: fixed !important;
  inset: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  z-index: 9999999 !important;
  background-color: #121316 !important;
  opacity: 0 !important;
  pointer-events: none !important;
  visibility: hidden !important;
  transition: opacity 0.45s cubic-bezier(0.16, 1, 0.3, 1), visibility 0.45s !important;
  display: flex !important;
  flex-direction: column !important;
  overflow: hidden !important;
}

.sp-offscreen-menu.is-open {
  opacity: 1 !important;
  pointer-events: auto !important;
  visibility: visible !important;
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
  padding: 30px clamp(24px, 4vw, 60px) !important;
  box-sizing: border-box !important;
  pointer-events: none !important;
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
  color: #f7f6f4 !important;
  padding: 8px 0 !important;
  transition: color 0.3s ease, transform 0.3s ease !important;
}

.sp-menu-close-btn:hover {
  color: #c5a059 !important;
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
  height: 24px !important;
  width: auto !important;
  filter: brightness(1.2) !important;
  display: block !important;
}

.sp-menu-top-contact {
  display: inline-flex !important;
  align-items: center !important;
  gap: 8px !important;
  color: #e5e2dc !important;
  text-decoration: none !important;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.16em !important;
  text-transform: uppercase !important;
  padding: 8px 16px !important;
  border: 1px solid rgba(255, 255, 255, 0.18) !important;
  border-radius: 2px !important;
  backdrop-filter: blur(8px) !important;
  -webkit-backdrop-filter: blur(8px) !important;
  transition: all 0.3s ease !important;
}

.sp-menu-top-contact:hover {
  color: #121316 !important;
  background-color: #ffffff !important;
  border-color: #ffffff !important;
}

/* Split View: Left List, Right Edge-to-Edge Full Screen Height Image */
.sp-menu-split {
  width: 100% !important;
  height: 100vh !important;
  display: flex !important;
  position: relative !important;
  overflow: hidden !important;
  box-sizing: border-box !important;
}

/* Left Column: List */
.sp-menu-list-col {
  width: 50% !important;
  height: 100% !important;
  display: flex !important;
  align-items: center !important;
  justify-content: flex-start !important;
  padding: 100px clamp(32px, 6vw, 100px) 40px !important;
  box-sizing: border-box !important;
  z-index: 5 !important;
  background-color: #121316 !important;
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

/* Springs hover dimming interaction (matching springs.estate exact feel) */
.sp-menu-nav-list:hover .sp-menu-nav-link {
  opacity: 0.22 !important;
}

.sp-menu-nav-item:hover .sp-menu-nav-link {
  opacity: 1 !important;
  color: #ffffff !important;
  transform: translateX(8px) !important;
}

.sp-menu-nav-item {
  position: relative !important;
  margin: 0 !important;
  padding: 0 !important;
}

.sp-menu-nav-link {
  display: inline-block !important;
  font-family: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", Georgia, serif !important;
  font-size: clamp(22px, 2.2vw, 30px) !important;
  font-weight: 300 !important;
  letter-spacing: -0.01em !important;
  line-height: 1.12 !important;
  color: #e5e2dc !important;
  text-decoration: none !important;
  padding: 4px 0 !important;
  opacity: 1 !important;
  transition: opacity 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99), color 0.25s ease, transform 0.3s cubic-bezier(0.2, 0, 0, 1) !important;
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
}

.sp-menu-img-item {
  position: absolute !important;
  inset: 0 !important;
  width: 100% !important;
  height: 100% !important;
  opacity: 0 !important;
  visibility: hidden !important;
  clip-path: inset(0 0 100% 0) !important;
  transition: opacity 0.5s cubic-bezier(0.25, 1, 0.5, 1), clip-path 0.65s cubic-bezier(0.25, 1, 0.5, 1), visibility 0.5s !important;
  overflow: hidden !important;
}

.sp-menu-img-item.is-active {
  opacity: 1 !important;
  visibility: visible !important;
  clip-path: inset(0 0 0% 0) !important;
  z-index: 2 !important;
}

.sp-menu-full-img {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  object-position: center !important;
  transform: scale(1.05) !important;
  transition: transform 0.75s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.sp-menu-img-item.is-active .sp-menu-full-img {
  transform: scale(1.0) !important;
}

.sp-menu-img-overlay {
  position: absolute !important;
  inset: 0 !important;
  background: linear-gradient(90deg, rgba(18, 19, 22, 0.35) 0%, rgba(18, 19, 22, 0.05) 50%, rgba(18, 19, 22, 0.2) 100%),
              linear-gradient(180deg, rgba(18, 19, 22, 0.25) 0%, transparent 40%, rgba(18, 19, 22, 0.35) 100%) !important;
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
    font-size: 32px !important;
  }
}

/* ==========================================================================
   ORIGINAL SILVERPINE WEBSITE FOOTER
   ========================================================================== */
.sp-original-footer {
  background-color: #121316 !important;
  color: #c2bfb9 !important;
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
  width: 180px !important;
  height: auto !important;
  display: block !important;
  filter: brightness(1.2) !important;
}

.sp-footer-brand-desc {
  font-size: 14px !important;
  line-height: 1.7 !important;
  color: #8c8983 !important;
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
  color: #e5e2dc !important;
  text-decoration: none !important;
  transition: all 0.3s ease !important;
}

.sp-footer-social-link:hover {
  background-color: #c5a059 !important;
  border-color: #c5a059 !important;
  color: #ffffff !important;
  transform: translateY(-2px) !important;
}

.sp-footer-col h3 {
  font-family: "Ivy Mode", "IvyMode-Light", Didot, Georgia, serif !important;
  font-size: 15px !important;
  font-weight: 400 !important;
  letter-spacing: 0.15em !important;
  text-transform: uppercase !important;
  color: #c5a059 !important;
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
  color: #a8a59f !important;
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
  color: #a8a59f !important;
  margin: 0 0 16px 0 !important;
}

.sp-footer-address-block a {
  color: #a8a59f !important;
  text-decoration: none !important;
  transition: color 0.25s ease !important;
}

.sp-footer-address-block a:hover {
  color: #c5a059 !important;
}

.sp-footer-bottom-bar {
  display: flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  padding-top: 32px !important;
  font-size: 13px !important;
  color: #6d6b66 !important;
}

.sp-footer-bottom-bar a {
  color: #8c8983 !important;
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
    menuModal.classList.add('is-open');
    menuModal.setAttribute('aria-hidden', 'false');
    document.body.classList.add('sp-menu-locked');
  }

  function closeMenu() {
    menuModal.classList.remove('is-open');
    menuModal.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('sp-menu-locked');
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

  navItems.forEach(function (item) {
    item.addEventListener('mouseenter', function () {
      const idx = this.getAttribute('data-index');
      
      navItems.forEach(function (it) { it.classList.remove('is-active'); });
      this.classList.add('is-active');

      imgItems.forEach(function (panel) {
        if (panel.getAttribute('data-index') === idx) {
          panel.classList.add('is-active');
        } else {
          panel.classList.remove('is-active');
        }
      });
    });
  });
});
</script>
"""

html = html.replace('</body>', styles_and_scripts + '\n</body>')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("SUCCESS: index.html rebuilt with full-bleed top-to-bottom image and without mouse effect!")
