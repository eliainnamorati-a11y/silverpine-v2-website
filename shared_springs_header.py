# Shared Springs.estate-style Frosted-Blur Sticky Header for ALL Silverpine pages
# - Left: 2-line architectural icon + MENU label (opens Springs off-screen menu)
# - Center: Full Silverpine wordmark at top -> morphs smoothly on scroll so JUST the 4-pine emblem icon stays centered
# - Right: EN | FR | DE language switcher
# - Scroll Effect: Frosted glass backdrop-filter: blur(16px) glides smoothly down from top with adaptive light/dark contrast

SPRINGS_HEADER_CSS = """
/* ==========================================================================
   SPRINGS.ESTATE-STYLE FROSTED BLUR STICKY HEADER
   Menu (Left) | Centered Silverpine Logo -> Icon on Scroll | Languages (Right)
   ========================================================================== */
.sp-springs-header {
  position: fixed !important;
  top: 0 !important;
  left: 0 !important;
  width: 100vw !important;
  z-index: 9500 !important;
  pointer-events: auto !important;
  box-sizing: border-box !important;
  color: #2d2d2d !important;
  transition: color 0.45s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-springs-header.is-on-dark {
  color: #ffffff !important;
}

/* Frosted Glass Blur Background Layer (slides smoothly down on scroll like springs.estate) */
.sp-hdr-bg {
  position: absolute !important;
  inset: 0 !important;
  width: 100% !important;
  height: 100% !important;
  transform: translateY(-104%) !important;
  backdrop-filter: blur(16px) saturate(135%) !important;
  -webkit-backdrop-filter: blur(16px) saturate(135%) !important;
  background-color: rgba(255, 255, 255, 0.72) !important;
  box-shadow: 0 1px 0 rgba(45, 45, 45, 0.1) !important;
  transition: transform 0.8s cubic-bezier(0.25, 0.74, 0.22, 0.99),
              background-color 0.45s ease,
              box-shadow 0.45s ease !important;
  pointer-events: none !important;
  z-index: 1 !important;
}

.sp-springs-header.is-on-dark .sp-hdr-bg {
  background-color: rgba(45, 45, 45, 0.48) !important;
  box-shadow: 0 1px 0 rgba(255, 255, 255, 0.14) !important;
}

.sp-springs-header.is-collapsed .sp-hdr-bg {
  transform: translateY(0) !important;
}

/* 3-Column Header Content Grid */
.sp-hdr-content {
  position: relative !important;
  z-index: 2 !important;
  width: 100% !important;
  display: grid !important;
  grid-template-columns: 1fr auto 1fr !important;
  align-items: center !important;
  padding: 26px clamp(24px, 4vw, 56px) !important;
  box-sizing: border-box !important;
  transition: padding 0.8s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-springs-header.is-collapsed .sp-hdr-content {
  padding: 13px clamp(24px, 4vw, 56px) !important;
}

/* Left: Menu Icon + Label */
.sp-hdr-left {
  display: flex !important;
  align-items: center !important;
  justify-content: flex-start !important;
}

.sp-hdr-menu-btn {
  background: transparent !important;
  border: none !important;
  padding: 6px 0 !important;
  margin: 0 !important;
  cursor: pointer !important;
  display: inline-flex !important;
  align-items: center !important;
  gap: 16px !important;
  color: inherit !important;
  text-decoration: none !important;
  transition: opacity 0.3s ease !important;
}

.sp-hdr-menu-btn:hover {
  opacity: 0.65 !important;
}

.sp-hdr-menu-icon {
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
}

.sp-hdr-menu-icon svg {
  width: 36px !important;
  height: 10px !important;
  display: block !important;
  transition: transform 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-hdr-menu-btn:hover .sp-hdr-menu-icon svg {
  transform: translateX(3px) !important;
}

.sp-hdr-menu-label {
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.18em !important;
  text-transform: uppercase !important;
  color: inherit !important;
  line-height: 1 !important;
}

/* Center: Full Silverpine Wordmark -> Morphs to Centered 4-Pine Icon on Scroll */
.sp-hdr-center {
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
}

.sp-hdr-brand {
  position: relative !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  height: 34px !important;
  min-width: 229px !important;
  text-decoration: none !important;
  color: inherit !important;
  transition: height 0.8s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-hdr-logo-full {
  height: 32px !important;
  min-height: 32px !important;
  max-height: 32px !important;
  width: auto !important;
  max-width: none !important;
  display: block !important;
  filter: brightness(0) !important;
  clip-path: polygon(0 0, 100% 0, 100% 100%, 0 100%) !important;
  opacity: 1 !important;
  transform: scale(1) !important;
  transition: clip-path 0.75s cubic-bezier(0.25, 0.74, 0.22, 0.99),
              opacity 0.55s cubic-bezier(0.25, 0.74, 0.22, 0.99),
              transform 0.75s cubic-bezier(0.25, 0.74, 0.22, 0.99),
              filter 0.4s ease !important;
}

.sp-springs-header.is-on-dark .sp-hdr-logo-full {
  filter: brightness(1.18) !important;
}

.sp-springs-header.is-collapsed .sp-hdr-logo-full {
  clip-path: polygon(50% 0, 50% 0, 50% 100%, 50% 100%) !important;
  opacity: 0 !important;
  transform: scale(0.9) !important;
  pointer-events: none !important;
}

/* Centered Silverpine 4-Pine Emblem Icon (stays in the middle when scrolled!) */
.sp-hdr-logo-icon {
  position: absolute !important;
  left: 50% !important;
  top: 50% !important;
  width: 34px !important;
  height: 34px !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  color: inherit !important;
  opacity: 0 !important;
  visibility: hidden !important;
  transform: translate(-50%, -50%) scale(0.72) !important;
  pointer-events: none !important;
  transition: opacity 0.55s cubic-bezier(0.25, 0.74, 0.22, 0.99) 0.14s,
              transform 0.7s cubic-bezier(0.25, 0.74, 0.22, 0.99) 0.08s,
              visibility 0s linear 0.6s,
              color 0.4s ease !important;
}

.sp-hdr-logo-icon svg {
  width: 100% !important;
  height: 100% !important;
  display: block !important;
}

.sp-springs-header.is-collapsed .sp-hdr-logo-icon {
  opacity: 1 !important;
  visibility: visible !important;
  transform: translate(-50%, -50%) scale(1) !important;
  pointer-events: auto !important;
  transition: opacity 0.55s cubic-bezier(0.25, 0.74, 0.22, 0.99) 0.14s,
              transform 0.7s cubic-bezier(0.25, 0.74, 0.22, 0.99) 0.08s,
              visibility 0s linear 0s,
              color 0.4s ease !important;
}

/* Right: Languages Switcher */
.sp-hdr-right {
  display: flex !important;
  align-items: center !important;
  justify-content: flex-end !important;
}

.sp-hdr-langs {
  display: inline-flex !important;
  align-items: center !important;
  gap: 8px !important;
  user-select: none !important;
}

.sp-hdr-lang {
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.15em !important;
  text-transform: uppercase !important;
  text-decoration: none !important;
  color: inherit !important;
  opacity: 0.5 !important;
  transition: opacity 0.25s ease !important;
}

.sp-hdr-lang:hover,
.sp-hdr-lang.is-active {
  opacity: 1 !important;
  font-weight: 600 !important;
}

.sp-hdr-lang-sep {
  font-size: 10px !important;
  color: inherit !important;
  opacity: 0.28 !important;
}

/* Responsive Mobile Tweaks */
@media (max-width: 768px) {
  .sp-hdr-content {
    padding: 18px 20px !important;
  }
  .sp-springs-header.is-collapsed .sp-hdr-content {
    padding: 12px 20px !important;
  }
  .sp-hdr-menu-label {
    display: none !important;
  }
  .sp-hdr-menu-icon svg {
    width: 28px !important;
  }
  .sp-hdr-brand {
    min-width: 150px !important;
    height: 30px !important;
  }
  .sp-hdr-logo-full {
    height: 24px !important;
    min-height: 24px !important;
    max-height: 24px !important;
  }
  .sp-hdr-logo-icon {
    width: 28px !important;
    height: 28px !important;
  }
  .sp-hdr-langs {
    gap: 6px !important;
  }
  .sp-hdr-lang {
    font-size: 10px !important;
  }
}

/* ==========================================================================
   ARCHITECTURAL CURTAIN SWIPE PAGE TRANSITION (SITE-WIDE)
   ========================================================================== */
.sp-page-swipe-curtain {
  position: fixed !important;
  inset: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  z-index: 999998 !important;
  background: linear-gradient(180deg, #ffffff 0%, #f8f8f8 100%) !important;
  border-top: 1px solid #e6e6e6 !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  pointer-events: none !important;
  transform: translateY(104%) !important;
  will-change: transform !important;
}

.sp-page-swipe-curtain .sp-curtain-emblem {
  width: 34px !important;
  height: 34px !important;
  color: #2d2d2d !important;
  opacity: 0 !important;
  transform: scale(0.92) !important;
  transition: opacity 0.35s ease, transform 0.45s cubic-bezier(0.22, 1, 0.36, 1) !important;
}

/* Instant cover on arriving page (before first paint) */
.sp-page-swipe-curtain.is-cover-instant {
  transition: none !important;
  transform: translateY(0%) !important;
  pointer-events: all !important;
}
.sp-page-swipe-curtain.is-cover-instant .sp-curtain-emblem {
  opacity: 0.9 !important;
  transform: scale(1) !important;
}

/* Smooth upward curtain wipe revealing the new page */
.sp-page-swipe-curtain.is-revealing {
  transition: transform 0.78s cubic-bezier(0.76, 0, 0.24, 1) !important;
  transform: translateY(-104%) !important;
  pointer-events: none !important;
}
.sp-page-swipe-curtain.is-revealing .sp-curtain-emblem {
  opacity: 0 !important;
  transform: translateY(-14px) scale(0.96) !important;
}

/* Smooth upward curtain swipe covering the outgoing page */
.sp-page-swipe-curtain.is-leaving {
  transition: transform 0.5s cubic-bezier(0.76, 0, 0.24, 1) !important;
  transform: translateY(0%) !important;
  pointer-events: all !important;
}
.sp-page-swipe-curtain.is-leaving .sp-curtain-emblem {
  opacity: 0.9 !important;
  transform: scale(1) !important;
  transition-delay: 0.12s !important;
}

/* Subtle content glide-in on non-home pages after curtain reveals */
body.sp-page-entering main {
  opacity: 0;
  transform: translateY(18px);
}
body.sp-page-entered main {
  opacity: 1;
  transform: translateY(0);
  transition: opacity 0.72s cubic-bezier(0.22, 1, 0.36, 1),
              transform 0.78s cubic-bezier(0.22, 1, 0.36, 1);
}

@media (prefers-reduced-motion: reduce) {
  .sp-page-swipe-curtain {
    display: none !important;
  }
  body.sp-page-entering main {
    opacity: 1 !important;
    transform: none !important;
  }
}

/* ==========================================================================
   MINIMAL ARCHITECTURAL COOKIE CARD (LENVAL-STYLE — SILVERPINE CHARCOAL)
   ========================================================================== */
.sp-cookie-bar {
  position: fixed !important;
  left: 20px !important;
  bottom: 20px !important;
  width: min(510px, calc(100vw - 40px)) !important;
  z-index: 9400 !important;
  background-color: rgba(45, 45, 45, 0.94) !important;
  backdrop-filter: blur(14px) saturate(120%) !important;
  -webkit-backdrop-filter: blur(14px) saturate(120%) !important;
  border: 1px solid rgba(255, 255, 255, 0.12) !important;
  border-radius: 0 !important;
  padding: 20px 24px 18px !important;
  color: #ffffff !important;
  box-sizing: border-box !important;
  box-shadow: 0 18px 44px rgba(0, 0, 0, 0.24) !important;
  opacity: 0 !important;
  transform: translateY(22px) !important;
  pointer-events: none !important;
  visibility: hidden !important;
  transition: opacity 0.6s cubic-bezier(0.22, 1, 0.36, 1),
              transform 0.65s cubic-bezier(0.22, 1, 0.36, 1),
              visibility 0.6s ease !important;
}

.sp-cookie-bar.is-visible {
  opacity: 1 !important;
  transform: translateY(0) !important;
  pointer-events: auto !important;
  visibility: visible !important;
}

body.sp-menu-locked .sp-cookie-bar {
  opacity: 0 !important;
  pointer-events: none !important;
}

.sp-cookie-head {
  display: flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  gap: 16px !important;
  margin-bottom: 6px !important;
}

.sp-cookie-label {
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 10px !important;
  font-weight: 600 !important;
  letter-spacing: 0.2em !important;
  text-transform: uppercase !important;
  color: rgba(255, 255, 255, 0.72) !important;
  line-height: 1.2 !important;
}

.sp-cookie-close {
  width: 24px !important;
  height: 24px !important;
  border-radius: 50% !important;
  border: none !important;
  background-color: rgba(255, 255, 255, 0.14) !important;
  color: rgba(255, 255, 255, 0.85) !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  cursor: pointer !important;
  padding: 0 !important;
  font-size: 13px !important;
  line-height: 1 !important;
  transition: background-color 0.25s ease, color 0.25s ease !important;
}
.sp-cookie-close:hover {
  background-color: rgba(255, 255, 255, 0.26) !important;
  color: #ffffff !important;
}

.sp-cookie-text {
  font-family: 'Ivy Mode', 'IvyMode-Light', Didot, Georgia, serif !important;
  font-size: 15px !important;
  font-weight: 300 !important;
  line-height: 1.48 !important;
  letter-spacing: 0.01em !important;
  color: rgba(255, 255, 255, 0.94) !important;
  margin: 0 0 20px 0 !important;
  padding-right: 18px !important;
}

.sp-cookie-actions {
  display: flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  gap: 20px !important;
  flex-wrap: wrap !important;
}

.sp-cookie-btns {
  display: inline-flex !important;
  align-items: center !important;
  gap: 22px !important;
}

.sp-cookie-btn {
  appearance: none !important;
  background: transparent !important;
  border: none !important;
  padding: 4px 0 5px 0 !important;
  margin: 0 !important;
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 10.5px !important;
  font-weight: 600 !important;
  letter-spacing: 0.16em !important;
  text-transform: uppercase !important;
  color: #ffffff !important;
  cursor: pointer !important;
  position: relative !important;
  line-height: 1.2 !important;
  transition: opacity 0.25s ease !important;
}

.sp-cookie-btn::after {
  content: '' !important;
  position: absolute !important;
  left: 0 !important;
  bottom: 0 !important;
  width: 0 !important;
  height: 1px !important;
  background-color: #ffffff !important;
  transition: width 0.32s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}
.sp-cookie-btn:hover::after {
  width: 100% !important;
}
.sp-cookie-btn--decline {
  color: rgba(255, 255, 255, 0.62) !important;
  font-weight: 500 !important;
}
.sp-cookie-btn--decline:hover {
  color: #ffffff !important;
}

.sp-cookie-policy {
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 9.5px !important;
  font-weight: 400 !important;
  letter-spacing: 0.14em !important;
  text-transform: uppercase !important;
  color: rgba(255, 255, 255, 0.48) !important;
  text-decoration: none !important;
  transition: color 0.25s ease !important;
}
.sp-cookie-policy:hover {
  color: rgba(255, 255, 255, 0.9) !important;
}

@media (max-width: 600px) {
  .sp-cookie-bar {
    left: 14px !important;
    right: 14px !important;
    bottom: 14px !important;
    width: auto !important;
    padding: 18px 20px 16px !important;
  }
}
"""

def make_springs_header(lang_path="index.html", start_dark=True):
    dark_cls = " is-on-dark" if start_dark else ""
    return f"""
  <!-- ARCHITECTURAL SWIPE PAGE TRANSITION CURTAIN -->
  <div id="spPageSwipeCurtain" class="sp-page-swipe-curtain" aria-hidden="true">
    <svg class="sp-curtain-emblem" viewBox="0 0 250 250" fill="currentColor" xmlns="http://www.w3.org/2000/svg">
      <path d="M134.15,64.57h17.9v-1.51s-13.79-5.29-18.93-11.96h10.1v-1.51l-1.53-1.65c-6.86-7.38-12.27-15.75-16.65-24.82l-.36-.74c-4.53,9.56-10.84,18.35-18.1,26.05l-1.1,1.17v1.51h10.1c-5.14,6.68-18.93,11.96-18.93,11.96v1.51h18.33c-5.52,7.11-22.11,11.96-22.11,11.96v1.51h28.62c-1.97,6.7-6.97,12.74-6.97,12.74h20.92s-5.15-6.12-7.22-12.74h28.88v-1.51s-17.1-4.94-22.94-11.96Z"/>
      <path d="M134.15,201.42h17.9v-1.51s-13.79-5.29-18.93-11.96h10.1v-1.51l-1.53-1.65c-6.86-7.38-12.27-15.75-16.65-24.82l-.36-.74c-4.53,9.56-10.84,18.35-18.1,26.05l-1.1,1.17v1.51h10.1c-5.14,6.68-18.93,11.96-18.93,11.96v1.51h18.33c-5.52,7.11-22.11,11.96-22.11,11.96v1.51h28.62c-1.97,6.7-6.97,12.74-6.97,12.74h20.92s-5.15-6.12-7.22-12.74h28.88v-1.51s-17.1-4.94-22.94-11.96Z"/>
      <path d="M74.21,132.99h17.9v-1.51s-13.79-5.29-18.93-11.96h10.1v-1.51l-1.53-1.65c-6.86-7.38-12.27-15.75-16.65-24.82l-.36-.74c-4.53,9.56-10.84,18.35-18.1,26.05l-1.1,1.17v1.51h10.1c-5.14,6.68-18.93,11.96-18.93,11.96v1.51h18.33c-5.52,7.11-22.11,11.96-22.11,11.96v1.51h28.62c-1.97,6.7-6.97,12.74-6.97,12.74h20.92s-5.15-6.12-7.22-12.74h28.88v-1.51s-17.1-4.94-22.94-11.96Z"/>
      <path d="M194.13,132.99h17.9v-1.51s-13.79-5.29-18.93-11.96h10.1v-1.51l-1.53-1.65c-6.86-7.38-12.27-15.75-16.65-24.82l-.36-.74c-4.53,9.56-10.84,18.35-18.1,26.05l-1.1,1.17v1.51h10.1c-5.14,6.68-18.93,11.96-18.93,11.96v1.51h18.33c-5.52,7.11-22.11,11.96-22.11,11.96v1.51h28.62c-1.97,6.7-6.97,12.74-6.97,12.74h20.92s-5.15-6.12-7.22-12.74h28.88v-1.51s-17.1-4.94-22.94-11.96Z"/>
    </svg>
  </div>
  <script>(function(){{try{{if(sessionStorage.getItem('sp_page_swipe')==='1'){{var c=document.getElementById('spPageSwipeCurtain');if(c)c.classList.add('is-cover-instant');if(!document.getElementById('silverpine-custom-preloader'))document.body.classList.add('sp-page-entering');}}}}catch(e){{}}}})();</script>

  <!-- SPRINGS.ESTATE-STYLE FROSTED BLUR STICKY HEADER -->
  <header class="sp-springs-header{dark_cls}" id="spSpringsHeader">
    <div class="sp-hdr-bg" aria-hidden="true"></div>
    <div class="sp-hdr-content">
      <!-- Left: Menu Button -->
      <div class="sp-hdr-left">
        <button class="sp-hdr-menu-btn sp-menu-toggle" type="button" aria-label="Open menu">
          <span class="sp-hdr-menu-icon" aria-hidden="true">
            <svg width="36" height="10" viewBox="0 0 36 10" fill="none" stroke="currentColor" stroke-width="1.25">
              <line x1="0" y1="2" x2="36" y2="2" />
              <line x1="0" y1="8" x2="36" y2="8" />
            </svg>
          </span>
          <span class="sp-hdr-menu-label">Menu</span>
        </button>
      </div>

      <!-- Center: Full Silverpine Logo -> Morphs to Centered 4-Pine Icon on Scroll -->
      <div class="sp-hdr-center">
        <a href="index.html" class="sp-hdr-brand" aria-label="Silverpine Home">
          <img src="assets/images/Silverpine-logo.webp" alt="Silverpine" class="sp-hdr-logo-full" />
          <span class="sp-hdr-logo-icon" aria-hidden="true">
            <svg viewBox="0 0 250 250" fill="currentColor" xmlns="http://www.w3.org/2000/svg">
              <path d="M134.15,64.57h17.9v-1.51s-13.79-5.29-18.93-11.96h10.1v-1.51l-1.53-1.65c-6.86-7.38-12.27-15.75-16.65-24.82l-.36-.74c-4.53,9.56-10.84,18.35-18.1,26.05l-1.1,1.17v1.51h10.1c-5.14,6.68-18.93,11.96-18.93,11.96v1.51h18.33c-5.52,7.11-22.11,11.96-22.11,11.96v1.51h28.62c-1.97,6.7-6.97,12.74-6.97,12.74h20.92s-5.15-6.12-7.22-12.74h28.88v-1.51s-17.1-4.94-22.94-11.96Z"/>
              <path d="M134.15,201.42h17.9v-1.51s-13.79-5.29-18.93-11.96h10.1v-1.51l-1.53-1.65c-6.86-7.38-12.27-15.75-16.65-24.82l-.36-.74c-4.53,9.56-10.84,18.35-18.1,26.05l-1.1,1.17v1.51h10.1c-5.14,6.68-18.93,11.96-18.93,11.96v1.51h18.33c-5.52,7.11-22.11,11.96-22.11,11.96v1.51h28.62c-1.97,6.7-6.97,12.74-6.97,12.74h20.92s-5.15-6.12-7.22-12.74h28.88v-1.51s-17.1-4.94-22.94-11.96Z"/>
              <path d="M74.21,132.99h17.9v-1.51s-13.79-5.29-18.93-11.96h10.1v-1.51l-1.53-1.65c-6.86-7.38-12.27-15.75-16.65-24.82l-.36-.74c-4.53,9.56-10.84,18.35-18.1,26.05l-1.1,1.17v1.51h10.1c-5.14,6.68-18.93,11.96-18.93,11.96v1.51h18.33c-5.52,7.11-22.11,11.96-22.11,11.96v1.51h28.62c-1.97,6.7-6.97,12.74-6.97,12.74h20.92s-5.15-6.12-7.22-12.74h28.88v-1.51s-17.1-4.94-22.94-11.96Z"/>
              <path d="M194.13,132.99h17.9v-1.51s-13.79-5.29-18.93-11.96h10.1v-1.51l-1.53-1.65c-6.86-7.38-12.27-15.75-16.65-24.82l-.36-.74c-4.53,9.56-10.84,18.35-18.1,26.05l-1.1,1.17v1.51h10.1c-5.14,6.68-18.93,11.96-18.93,11.96v1.51h18.33c-5.52,7.11-22.11,11.96-22.11,11.96v1.51h28.62c-1.97,6.7-6.97,12.74-6.97,12.74h20.92s-5.15-6.12-7.22-12.74h28.88v-1.51s-17.1-4.94-22.94-11.96Z"/>
            </svg>
          </span>
        </a>
      </div>

      <!-- Right: Language Switcher -->
      <div class="sp-hdr-right">
        <div class="sp-hdr-langs" aria-label="Language selection">
          <span class="sp-hdr-lang is-active">EN</span>
          <span class="sp-hdr-lang-sep">|</span>
          <a href="fr/{lang_path}" class="sp-hdr-lang" title="Français">FR</a>
          <span class="sp-hdr-lang-sep">|</span>
          <a href="de/{lang_path}" class="sp-hdr-lang" title="Deutsch">DE</a>
        </div>
      </div>
    </div>
  </header>
"""

SPRINGS_HEADER_JS = """
<script id="sp-springs-header-script">
document.addEventListener('DOMContentLoaded', function () {
  const hdr = document.getElementById('spSpringsHeader');
  if (hdr) {
    const darkSelectors = '[data-header-theme="dark"], #sp-hero-section, #spDreamProcessSection, .sp-land-hero, .sp-original-footer';
    const darkEls = document.querySelectorAll(darkSelectors);

    function updateSpringsHeader() {
      const y = window.scrollY || window.pageYOffset || 0;
      hdr.classList.toggle('is-collapsed', y > 48);

      let onDark = false;
      const probeY = 34;
      darkEls.forEach(function (sec) {
        const r = sec.getBoundingClientRect();
        if (r.height > 0 && r.top <= probeY && r.bottom >= probeY) {
          onDark = true;
        }
      });
      hdr.classList.toggle('is-on-dark', onDark);
    }

    window.addEventListener('scroll', updateSpringsHeader, { passive: true });
    window.addEventListener('resize', updateSpringsHeader, { passive: true });
    updateSpringsHeader();
  }

  // Architectural Upward Curtain Swipe Page Transitions
  const curtain = document.getElementById('spPageSwipeCurtain');
  if (!curtain) return;

  function revealIncomingPage() {
    const wasSwiping = curtain.classList.contains('is-cover-instant');
    try { sessionStorage.removeItem('sp_page_swipe'); } catch (e) {}
    if (wasSwiping) {
      requestAnimationFrame(function () {
        requestAnimationFrame(function () {
          curtain.classList.remove('is-cover-instant');
          curtain.classList.add('is-revealing');
          document.body.classList.remove('sp-page-entering');
          document.body.classList.add('sp-page-entered');
          if (document.getElementById('sp-hero-section')) {
            document.body.classList.add('sp-hero-ready');
          }
          setTimeout(function () {
            curtain.classList.remove('is-revealing');
          }, 840);
        });
      });
    } else {
      document.body.classList.remove('sp-page-entering');
    }
  }

  revealIncomingPage();

  // Safety reset for browser Back/Forward cache (bfcache)
  window.addEventListener('pageshow', function (evt) {
    if (evt.persisted) {
      curtain.classList.remove('is-leaving', 'is-cover-instant', 'is-revealing');
      document.body.classList.remove('sp-page-entering');
      document.body.classList.add('sp-page-entered');
      if (document.getElementById('sp-hero-section')) {
        document.body.classList.add('sp-hero-ready');
      }
    }
  });

  // Intercept internal page navigation for smooth upward swipe transition
  let isNavigating = false;
  document.addEventListener('click', function (e) {
    if (isNavigating) return;
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;

    const link = e.target.closest('a[href]');
    if (!link) return;

    const href = link.getAttribute('href') || '';
    if (!href || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:') || href.startsWith('javascript:')) return;
    if (link.target && link.target.toLowerCase() === '_blank') return;
    if (link.hasAttribute('download') || /\.pdf(\?|$)/i.test(href)) return;

    let dest;
    try {
      dest = new URL(href, window.location.href);
    } catch (err) {
      return;
    }
    if (dest.origin !== window.location.origin) return;
    if (dest.pathname === window.location.pathname && dest.search === window.location.search) return;

    e.preventDefault();
    isNavigating = true;

    try { sessionStorage.setItem('sp_page_swipe', '1'); } catch (err) {}

    // Reset curtain cleanly below viewport, then swipe smoothly up to cover
    curtain.classList.remove('is-revealing', 'is-cover-instant');
    curtain.style.transition = 'none';
    curtain.style.transform = 'translateY(104%)';
    void curtain.offsetHeight;
    curtain.style.transition = '';
    curtain.style.transform = '';
    curtain.classList.add('is-leaving');

    setTimeout(function () {
      window.location.href = dest.href;
    }, 480);
  }, true);

  // Minimal Architectural Cookie Card (Lenval-style, Silverpine charcoal)
  (function initCookieCard() {
    var CONSENT_KEY = 'sp_cookie_consent_v1';
    try {
      if (localStorage.getItem(CONSENT_KEY)) return;
    } catch (e) {}

    var bar = document.createElement('aside');
    bar.id = 'spCookieBar';
    bar.className = 'sp-cookie-bar';
    bar.setAttribute('role', 'dialog');
    bar.setAttribute('aria-label', 'Cookie preferences');
    bar.innerHTML =
      '<div class="sp-cookie-head">' +
        '<span class="sp-cookie-label">Cookies</span>' +
        '<button type="button" class="sp-cookie-close" data-sp-cookie="decline" aria-label="Dismiss cookie notice">&times;</button>' +
      '</div>' +
      '<p class="sp-cookie-text">Silverpine uses cookies to deliver a considered browsing experience. No data is shared with third parties.</p>' +
      '<div class="sp-cookie-actions">' +
        '<div class="sp-cookie-btns">' +
          '<button type="button" class="sp-cookie-btn" data-sp-cookie="accept">Accept</button>' +
          '<button type="button" class="sp-cookie-btn sp-cookie-btn--decline" data-sp-cookie="decline">Decline</button>' +
        '</div>' +
        '<a href="privacy-policy.html" class="sp-cookie-policy">Privacy Policy</a>' +
      '</div>';

    document.body.appendChild(bar);

    var showDelay = document.getElementById('silverpine-custom-preloader') ? 2100 : 850;
    setTimeout(function () {
      bar.classList.add('is-visible');
    }, showDelay);

    bar.addEventListener('click', function (ev) {
      var btn = ev.target.closest('[data-sp-cookie]');
      if (!btn) return;
      var choice = btn.getAttribute('data-sp-cookie') || 'accepted';
      try { localStorage.setItem(CONSENT_KEY, choice); } catch (e) {}
      bar.classList.remove('is-visible');
      setTimeout(function () {
        if (bar.parentNode) bar.parentNode.removeChild(bar);
      }, 650);
    });
  })();
});
</script>
"""
