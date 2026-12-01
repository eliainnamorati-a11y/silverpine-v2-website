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
"""

def make_springs_header(lang_path="index.html", start_dark=True):
    dark_cls = " is-on-dark" if start_dark else ""
    return f"""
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
  if (!hdr) return;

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
});
</script>
"""
