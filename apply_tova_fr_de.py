import os

BASE_DIR = "/Users/eliainnamorati/Desktop/silverpine website"

def update_lang(lang, eyebrow, lead, btn, t1, t2, narrative, q_text, role, c_dir, c_label, pill_text):
    path = os.path.join(BASE_DIR, lang, "index.html")
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()

    section_template = """<!-- ============================================================
     TOVA-STYLE EDITORIAL SECTION (TOTAL CLARITY & PHILOSOPHY)
     Modeled directly after Andermatt TØVA TextAndMedia & Lead Layout
     ============================================================ -->
<section class="sp-tova-editorial-section" id="spTotalClaritySection">
  <div class="sp-tova-editorial-container">
    
    <!-- Top Editorial Header & Lead Statement (matching TØVA unboxed lead) -->
    <div class="sp-tova-editorial-top">
      <span class="sp-tova-editorial-eyebrow">__EYEBROW__</span>
      <h2 class="sp-tova-editorial-lead">
        __LEAD__
      </h2>
      <div class="sp-tova-top-action">
        <a href="about-us.html" class="sp-tova-btn">__BTN__</a>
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
              <span class="sp-title-line"><span class="sp-title-inner">__T1__</span></span>
              <span class="sp-title-line"><span class="sp-title-inner">__T2__</span></span>
            </h3>
            <p class="sp-tova-narrative" id="spTovaNarrative">
              __NARRATIVE__
            </p>
          </div>

          <blockquote class="sp-tova-quote" id="spTovaQuote">
            <span class="sp-tova-quote-line" id="spTovaQuoteLine"></span>
            <p class="sp-tova-quote-text">
              __QTEXT__
            </p>
            <footer class="sp-tova-quote-footer">
              <cite class="sp-tova-quote-name">Stefan Meister</cite>
              <span class="sp-tova-quote-role">__ROLE__</span>
            </footer>
          </blockquote>
        </div>
      </div>

      <!-- Column 2: Architectural Channel (with Line 2 on right, Directional Credit) -->
      <div class="sp-tova-credit-col">
        <span class="sp-tova-hairline"></span>
        <div class="sp-tova-credit-wrap">
          <span class="sp-tova-credit-dir">__CDIR__</span>
          <p class="sp-tova-credit-label">__CLABEL__</p>
        </div>
      </div>

      <!-- Column 3: Right Media Column (Tall Portrait with Continuous Parallax Scrub & Floating Cursor) -->
      <div class="sp-tova-media-col">
        <div class="sp-tova-image-frame" id="spTovaMediaFrame">
          <img 
            src="../assets/images/Untitled-design-62_cropped_processed_by_imagy.png" 
            alt="Stefan Meister et Marco Meister — Silverpine" 
            class="sp-tova-team-img"
            id="spTovaTeamImg"
            loading="lazy"
          />
          <div class="sp-tova-cursor-wrapper" id="spTovaCursor">
            <span class="sp-tova-cursor-pill">__PILL__</span>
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

    // 2. Kinetic Line-Mask Reveal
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
        gsap.to(cursor, {
          x: e.clientX,
          y: e.clientY,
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

    section_template = section_template.replace("__EYEBROW__", eyebrow)
    section_template = section_template.replace("__LEAD__", lead)
    section_template = section_template.replace("__BTN__", btn)
    section_template = section_template.replace("__T1__", t1)
    section_template = section_template.replace("__T2__", t2)
    section_template = section_template.replace("__NARRATIVE__", narrative)
    section_template = section_template.replace("__QTEXT__", q_text)
    section_template = section_template.replace("__ROLE__", role)
    section_template = section_template.replace("__CDIR__", c_dir)
    section_template = section_template.replace("__CLABEL__", c_label)
    section_template = section_template.replace("__PILL__", pill_text)

    idx1 = html.find('id="spTotalClaritySection"')
    start = html.rfind('<section', 0, idx1)
    idx_script = html.find('id="sp-tova-editorial-parallax-script"')
    end = html.find('</script>', idx_script) + 9
    html = html[:start] + section_template + html[end:]
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Updated {lang}/index.html with TØVA scroll layout!")

# French
update_lang(
    "fr",
    "GROUPE SILVERPINE",
    "Nous croyons que bâtir votre résidence d'exception doit être une expérience aussi gratifiante que d'y vivre. Notre processus est personnel, transparent et rigoureux.",
    "À propos de nous",
    "Une clarté totale du",
    "début à la fin",
    "De la vision architecturale initiale et l'acquisition foncière jusqu'à l'artisanat de précision et la remise des clés, nous orchestrons chaque étape avec une exigence absolue et les plus hauts standards suisses.",
    "« Notre capital est patient, notre perspective générationnelle et notre mandat sans compromis : bâtir une valeur durable qui traverse les décennies. »",
    "Fondateur &amp; Président",
    "(Droite)",
    "Stefan &amp; Marco Meister &bull; Groupe Silverpine",
    "Silverpine"
)

# German
update_lang(
    "de",
    "SILVERPINE-GRUPPE",
    "Wir glauben, dass der Bau Ihres Traumhauses genauso bereichernd sein sollte wie das Wohnen darin. Unser Prozess ist persönlich, transparent und effizient.",
    "Über uns",
    "Volle Transparenz von",
    "Anfang bis Ende",
    "Von der ersten architektonischen Vision und dem Baulandankauf bis hin zu meisterhafter Handwerkskunst und Schlüsselübergabe steuern wir jede Phase mit kompromissloser Präzision und Schweizer Qualitätsstandards.",
    "„Unser Kapital ist geduldig, unsere Perspektive generationenübergreifend und unser Anspruch kompromisslos: Wir schaffen bleibende Werte, die über Jahrzehnte Bestand haben.“",
    "Gründer &amp; Präsident",
    "(Rechts)",
    "Stefan &amp; Marco Meister &bull; Silverpine-Gruppe",
    "Silverpine"
)

