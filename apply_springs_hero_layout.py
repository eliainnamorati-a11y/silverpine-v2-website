import re
import os

with open('build_legacy_v3.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Update hero_video_html to exact Springs.estate text positioning
new_springs_hero_html = """
<!-- SPRINGS.ESTATE-STYLE LUXURY HERO (EXACT TEXT POSITIONING & VIDEO BACKGROUND) -->
<section class="sp-springs-hero" id="sp-hero-section">
  <!-- Looping Background Video -->
  <div class="sp-springs-hero-media">
    <video autoplay muted loop playsinline poster="assets/images/silverpine-s1.webp" class="sp-springs-hero-video" preload="auto">
      <source src="assets/images/domaine-de-bellevue-project.mp4" type="video/mp4">
    </video>
    <div class="sp-springs-hero-vignette"></div>
  </div>

  <!-- Springs Caption Stage (100vh) -->
  <div class="sp-springs-hero-caption">
    
    <!-- Middle-Left: Narrative text (Springs text-t1 positioning) -->
    <div class="sp-springs-hero-narrative">
      <span class="sp-springs-hero-eyebrow">SWISS ARCHITECTURAL RESIDENCES</span>
      <p class="sp-springs-hero-desc">
        We are a real estate developer in Switzerland, creating homes defined by quality, design, and a thoughtful approach to modern living.
      </p>
      <div class="sp-springs-hero-links">
        <a href="our-projects.html" class="sp-springs-hero-btn-pill">
          <span>OUR PROJECTS</span>
          <svg viewBox="0 0 16 16" fill="none" width="13" height="13">
            <path d="M3 8h10M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </a>
        <a href="about-us.html" class="sp-springs-hero-btn-ghost">
          <span>ABOUT US</span>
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

# Replace hero_video_html definition
s_hero = code.find('hero_video_html = """')
e_hero = code.find('"""\n\nm_sec0', s_hero)
if s_hero != -1 and e_hero != -1:
    code = code[:s_hero] + 'hero_video_html = """' + new_springs_hero_html + code[e_hero + 3:]
    print("Updated hero_video_html in build_legacy_v3.py")

# 2. Update Hero CSS in build_legacy_v3.py
old_hero_css_start = code.find("/* ==========================================================================\n   SILVERPINE CINEMATIC HERO VIDEO BACKGROUND\n   ========================================================================== */")
old_hero_css_end = code.find("/* ==========================================================================\n   SPRINGS.ESTATE-STYLE OFF-SCREEN MENU", old_hero_css_start)

new_hero_css = """/* ==========================================================================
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
  background-color: #121316 !important;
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
    radial-gradient(ellipse at 85% 85%, rgba(18, 19, 22, 0.45) 0%, transparent 60%),
    radial-gradient(ellipse at 15% 50%, rgba(18, 19, 22, 0.5) 0%, transparent 65%),
    linear-gradient(180deg, rgba(18, 19, 22, 0.45) 0%, rgba(18, 19, 22, 0.1) 40%, rgba(18, 19, 22, 0.72) 100%),
    linear-gradient(90deg, rgba(18, 19, 22, 0.55) 0%, transparent 55%, rgba(18, 19, 22, 0.45) 100%) !important;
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
  max-width: clamp(280px, 26vw, 410px) !important;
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
  color: #c5a059 !important;
  margin-bottom: 16px !important;
}

.sp-springs-hero-desc {
  font-family: "TT Commons Pro", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: clamp(15px, 1.3vw, 18px) !important;
  font-weight: 300 !important;
  line-height: 1.55 !important;
  letter-spacing: -0.015em !important;
  color: #f7f6f4 !important;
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
  color: #121316 !important;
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
  background-color: #c5a059 !important;
  color: #ffffff !important;
  transform: translateY(-2px) !important;
  box-shadow: 0 8px 22px rgba(197, 160, 89, 0.35) !important;
}

.sp-springs-hero-btn-ghost {
  display: inline-flex !important;
  align-items: center !important;
  background-color: rgba(18, 19, 22, 0.3) !important;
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

/* Bottom-Right: Springs h0 text-right positioning */
.sp-springs-hero-title-col {
  position: absolute !important;
  bottom: clamp(36px, 6vh, 76px) !important;
  right: clamp(28px, 6vw, 90px) !important;
  text-align: right !important;
  max-width: clamp(520px, 62vw, 920px) !important;
  pointer-events: auto !important;
  z-index: 6 !important;
}

.sp-springs-hero-heading {
  font-family: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", "Playfair Display", Georgia, serif !important;
  font-size: clamp(48px, 6.8vw, 104px) !important;
  font-weight: 300 !important;
  line-height: 0.92 !important;
  letter-spacing: -0.025em !important;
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
  color: #f7f6f4 !important;
  text-decoration: none !important;
  pointer-events: auto !important;
  z-index: 6 !important;
  background: rgba(18, 19, 22, 0.25) !important;
  backdrop-filter: blur(8px) !important;
  -webkit-backdrop-filter: blur(8px) !important;
  transition: all 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-springs-hero-scroll-btn:hover {
  border-color: #c5a059 !important;
  color: #c5a059 !important;
  background: rgba(18, 19, 22, 0.5) !important;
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
"""

if old_hero_css_start != -1 and old_hero_css_end != -1:
    code = code[:old_hero_css_start] + new_hero_css + "\n" + code[old_hero_css_end:]
    print("Replaced hero CSS with Springs layout")

with open('build_legacy_v3.py', 'w', encoding='utf-8') as f:
    f.write(code)

print("build_legacy_v3.py updated successfully.")
