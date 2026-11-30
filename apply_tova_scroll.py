import os
import re

BASE_DIR = "/Users/eliainnamorati/Desktop/silverpine website"
CSS_PATH = os.path.join(BASE_DIR, "assets", "css", "styles.css")

# 1. Append/update CSS in styles.css
with open(CSS_PATH, "r", encoding="utf-8") as f:
    css = f.read()

tova_flip_css = """
/* ============================================================
   TØVA-STYLE EXACT PARALLAX & FLIPPED GRID (MATCHING ANDERMATT-TOVA)
   ============================================================ */
.sp-tova-grid.sp-tova-flip {
  display: grid;
  grid-template-columns: 1.2fr 0.35fr 1fr;
  align-items: start;
  position: relative;
  column-gap: 0;
}

.sp-tova-flip .sp-tova-content-col {
  padding-right: 48px;
  padding-left: 0;
  position: relative;
}

.sp-tova-flip .sp-tova-sticky-content {
  position: sticky;
  top: 130px;
  align-self: start;
}

.sp-tova-flip .sp-tova-credit-col {
  position: relative;
  height: 100%;
  min-height: 820px;
}

.sp-tova-credit-wrap {
  position: sticky;
  top: 140px;
  padding: 0 18px;
  font-family: inherit;
  color: #8e877e;
  font-size: 12px;
  line-height: 1.4;
}

.sp-tova-credit-dir {
  display: block;
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.14em;
  color: #8e877e;
  margin-bottom: 6px;
  font-weight: 500;
}

.sp-tova-credit-label {
  font-size: 12px;
  color: #6d5c4a;
  margin: 0;
  line-height: 1.5;
}

.sp-tova-flip .sp-tova-media-col {
  padding-left: 36px;
  padding-right: 0;
  position: relative;
  height: 100%;
}

.sp-tova-flip .sp-tova-image-frame {
  position: relative;
  width: 100%;
  min-height: 820px;
  border-radius: 2px;
  overflow: hidden;
  background-color: #f2efe9;
  box-shadow: 0 14px 40px rgba(0, 0, 0, 0.05);
  cursor: pointer;
}

.sp-tova-flip .sp-tova-team-img {
  position: absolute;
  top: -12%;
  left: 0;
  width: 100%;
  height: 124%;
  object-fit: cover;
  object-position: center 20%;
  will-change: transform;
}

/* Floating Magnetic Cursor (Andermatt TØVA MediaBlock style) */
.sp-tova-cursor-wrapper {
  position: fixed;
  top: 0;
  left: 0;
  pointer-events: none;
  opacity: 0;
  z-index: 9999;
  transition: opacity 0.25s ease;
  transform: translate(-50%, -50%);
  display: flex;
  align-items: center;
  justify-content: center;
}

.sp-tova-cursor-wrapper.is-active {
  opacity: 1;
}

.sp-tova-cursor-pill {
  background: rgba(28, 28, 26, 0.88);
  backdrop-filter: blur(8px);
  color: #ffffff;
  padding: 8px 18px;
  border-radius: 100px;
  font-size: 11px;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  font-weight: 500;
  border: 1px solid rgba(255, 255, 255, 0.22);
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.25);
}

@media (max-width: 1024px) {
  .sp-tova-grid.sp-tova-flip {
    grid-template-columns: 1fr;
    gap: 48px;
  }
  .sp-tova-flip .sp-tova-content-col {
    padding-right: 0;
    order: 1;
  }
  .sp-tova-flip .sp-tova-sticky-content {
    position: static;
  }
  .sp-tova-flip .sp-tova-credit-col {
    display: none;
  }
  .sp-tova-flip .sp-tova-media-col {
    padding-left: 0;
    order: 2;
  }
  .sp-tova-flip .sp-tova-image-frame {
    min-height: 520px;
  }
}
"""

if ".sp-tova-flip" not in css:
    with open(CSS_PATH, "a", encoding="utf-8") as f:
        f.write(tova_flip_css)
    print("Appended .sp-tova-flip CSS to styles.css")
else:
    print(".sp-tova-flip CSS already exists")


# 2. Section HTML & JS in index.html (EN)
en_tova_section = """<!-- ============================================================
     TOVA-STYLE EDITORIAL SECTION (TOTAL CLARITY & PHILOSOPHY)
     Modeled directly after Andermatt TØVA TextAndMedia & Lead Layout
     ============================================================ -->
<section class="sp-tova-editorial-section" id="spTotalClaritySection">
  <div class="sp-tova-editorial-container">
    
    <!-- Top Editorial Header & Lead Statement (matching TØVA unboxed lead) -->
    <div class="sp-tova-editorial-top">
      <span class="sp-tova-editorial-eyebrow">SILVERPINE GROUP</span>
      <h2 class="sp-tova-editorial-lead">
        We believe building your dream home should be as rewarding as living in it. Our process is personal, transparent, and efficient.
      </h2>
      <div class="sp-tova-top-action">
        <a href="about-us.html" class="sp-tova-btn">About Us</a>
      </div>
    </div>

    <!-- TØVA-Style Flipped Grid: Text on Left (Sticky), Credit in Center, Media on Right (Parallax) -->
    <div class="sp-tova-grid sp-tova-flip">
      
      <!-- Column 1: Left Content Column (Sticky Anchored Narrative & Founder Quote) -->
      <div class="sp-tova-content-col">
        <span class="sp-tova-hairline"></span>
        <div class="sp-tova-sticky-content">
          <div class="sp-tova-text-block" id="spTovaTextBlock">
            <h3 class="sp-tova-section-title" id="spTovaTitle">
              <span class="sp-title-line"><span class="sp-title-inner">Total clarity from</span></span>
              <span class="sp-title-line"><span class="sp-title-inner">start to finish</span></span>
            </h3>
            <p class="sp-tova-narrative" id="spTovaNarrative">
              From initial architectural vision and land acquisition to precision craftsmanship and handover, we manage every facet of development with meticulous attention to detail and unwavering Swiss standards.
            </p>
          </div>

          <blockquote class="sp-tova-quote" id="spTovaQuote">
            <span class="sp-tova-quote-line" id="spTovaQuoteLine"></span>
            <p class="sp-tova-quote-text">
              “Our capital is patient, our perspective generational, and our mandate uncompromising: to build sustainable value that compounds over decades.”
            </p>
            <footer class="sp-tova-quote-footer">
              <cite class="sp-tova-quote-name">Stefan Meister</cite>
              <span class="sp-tova-quote-role">Founder &amp; President</span>
            </footer>
          </blockquote>
        </div>
      </div>

      <!-- Column 2: Architectural Channel (with Line 2 on right, Directional Credit) -->
      <div class="sp-tova-credit-col">
        <span class="sp-tova-hairline"></span>
        <div class="sp-tova-credit-wrap">
          <span class="sp-tova-credit-dir">(Right)</span>
          <p class="sp-tova-credit-label">Stefan &amp; Marco Meister &bull; Silverpine Group</p>
        </div>
      </div>

      <!-- Column 3: Right Media Column (Tall Portrait with Continuous Parallax Scrub & Floating Cursor) -->
      <div class="sp-tova-media-col">
        <div class="sp-tova-image-frame" id="spTovaMediaFrame">
          <img 
            src="assets/images/Untitled-design-62_cropped_processed_by_imagy.png" 
            alt="Stefan Meister and Marco Meister — Silverpine Group" 
            class="sp-tova-team-img"
            id="spTovaTeamImg"
            loading="lazy"
          />
          <div class="sp-tova-cursor-wrapper" id="spTovaCursor">
            <span class="sp-tova-cursor-pill">Silverpine</span>
          </div>
        </div>
      </div>

    </div>
  </div>
</section>

<!-- TØVA-Style Parallax Image Scrub & Editorial Typography Scroll Effect -->
<script id="sp-tova-editorial-parallax-script">
(function() {
  function initEditorialScrollEffect() {
    var section = document.getElementById('spTotalClaritySection');
    if (!section) return;

    if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') {
      var inners = section.querySelectorAll('.sp-title-inner, .sp-tova-narrative, .sp-tova-quote, .sp-tova-quote-text, .sp-tova-quote-footer');
      inners.forEach(function(el) { el.style.opacity = '1'; el.style.transform = 'none'; });
      return;
    }

    gsap.registerPlugin(ScrollTrigger);

    // 1. Vertical Architectural Hairlines Draw Down
    var hairlines = section.querySelectorAll('.sp-tova-hairline');
    if (hairlines.length) {
      gsap.fromTo(hairlines,
        { scaleY: 0 },
        {
          scaleY: 1,
          duration: 1.3,
          stagger: 0.15,
          ease: 'power2.out',
          scrollTrigger: {
            trigger: section,
            start: 'top 75%',
            toggleActions: 'play none none reverse'
          }
        }
      );
    }

    // 2. Kinetic Line-Mask Reveal on "Total clarity from start to finish"
    var titleInners = section.querySelectorAll('#spTovaTitle .sp-title-inner');
    var narrative = section.querySelector('#spTovaNarrative');

    if (titleInners.length) {
      var textTl = gsap.timeline({
        scrollTrigger: {
          trigger: '#spTovaTextBlock',
          start: 'top 82%',
          toggleActions: 'play none none reverse'
        }
      });

      textTl.fromTo(titleInners,
        { yPercent: 115, opacity: 0 },
        {
          yPercent: 0,
          opacity: 1,
          duration: 1.15,
          stagger: 0.16,
          ease: 'power3.out'
        },
        0
      );

      if (narrative) {
        textTl.fromTo(narrative,
          { y: 24, opacity: 0 },
          {
            y: 0,
            opacity: 1,
            duration: 1.05,
            ease: 'power3.out'
          },
          0.30
        );
      }
    }

    // 3. Parallax Scrub on Media Image (Stefan & Marco portrait) - TØVA Effect
    var img = section.querySelector('#spTovaTeamImg');
    if (img) {
      gsap.fromTo(img,
        { yPercent: -12, scale: 1.08 },
        {
          yPercent: 12,
          scale: 1.0,
          ease: 'none',
          scrollTrigger: {
            trigger: section,
            start: 'top bottom',
            end: 'bottom top',
            scrub: 1.2
          }
        }
      );
    }

    // 4. Founder Quote Scroll Reveal & Gold Accent Hairline
    var quote = section.querySelector('#spTovaQuote');
    var quoteLine = section.querySelector('#spTovaQuoteLine');
    var quoteText = section.querySelector('.sp-tova-quote-text');
    var quoteFooter = section.querySelector('.sp-tova-quote-footer');

    if (quote) {
      var quoteTl = gsap.timeline({
        scrollTrigger: {
          trigger: quote,
          start: 'top 85%',
          toggleActions: 'play none none reverse'
        }
      });

      if (quoteLine) {
        quoteTl.fromTo(quoteLine,
          { scaleX: 0 },
          { scaleX: 1, duration: 0.75, ease: 'power2.out' },
          0
        );
      }

      if (quoteText) {
        quoteTl.fromTo(quoteText,
          { y: 18, opacity: 0 },
          { y: 0, opacity: 1, duration: 0.95, ease: 'power2.out' },
          0.15
        );
      }

      if (quoteFooter) {
        quoteTl.fromTo(quoteFooter,
          { opacity: 0 },
          { opacity: 1, duration: 0.8, ease: 'power2.out' },
          0.35
        );
      }
    }

    // 5. Floating Magnetic Cursor on Image (Andermatt TØVA effect)
    var frame = document.getElementById('spTovaMediaFrame');
    var cursor = document.getElementById('spTovaCursor');
    if (frame && cursor && window.matchMedia('(hover: hover)').matches) {
      frame.addEventListener('mousemove', function(e) {
        cursor.classList.add('is-active');
        var rect = frame.getBoundingClientRect();
        var x = e.clientX;
        var y = e.clientY;
        gsap.to(cursor, {
          x: x,
          y: y,
          duration: 0.18,
          ease: 'power2.out'
        });
      });
      frame.addEventListener('mouseleave', function() {
        cursor.classList.remove('is-active');
      });
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initEditorialScrollEffect);
  } else {
    initEditorialScrollEffect();
  }
})();
</script>"""

# Replace in index.html
with open(os.path.join(BASE_DIR, "index.html"), "r", encoding="utf-8") as f:
    en_html = f.read()

pattern = r'<!-- ============================================================.*?spTotalClaritySection.*?sp-tova-editorial-parallax-script.*?</script>'
match = re.search(pattern, en_html, re.DOTALL)
if match:
    en_html = en_html[:match.start()] + en_tova_section + en_html[match.end():]
    with open(os.path.join(BASE_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(en_html)
    print("Updated index.html with TØVA scroll layout!")
else:
    print("Pattern not matched in index.html, checking manual slice...")
    idx1 = en_html.find('id="spTotalClaritySection"')
    start = en_html.rfind('<section', 0, idx1)
    idx_script = en_html.find('id="sp-tova-editorial-parallax-script"')
    end = en_html.find('</script>', idx_script) + 9
    en_html = en_html[:start] + en_tova_section + en_html[end:]
    with open(os.path.join(BASE_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(en_html)
    print("Replaced spTotalClaritySection in index.html via manual slice!")

