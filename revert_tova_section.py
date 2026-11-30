import os

BASE_DIR = "/Users/eliainnamorati/Desktop/silverpine website"

def revert_page(lang, eyebrow, lead, btn, t1, t2, narrative, q_text, role):
    path = os.path.join(BASE_DIR, lang, "index.html") if lang else os.path.join(BASE_DIR, "index.html")
    img_prefix = "../assets/images/" if lang else "assets/images/"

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

    <!-- Three-Column Editorial Grid with 3 Vertical Hairlines (matching TØVA TextAndMedia & media_1790943159532.png) -->
    <div class="sp-tova-grid">
      
      <!-- Column 1: Left Media Column (with Line 1 on right) -->
      <div class="sp-tova-media-col">
        <span class="sp-tova-hairline"></span>
        <div class="sp-tova-image-frame" id="spTovaMediaFrame">
          <img 
            src="__IMGPREFIX__Untitled-design-62_cropped_processed_by_imagy.png" 
            alt="Stefan Meister and Marco Meister — Silverpine Group" 
            class="sp-tova-team-img"
            id="spTovaTeamImg"
            loading="lazy"
          />
        </div>
      </div>

      <!-- Column 2: Architectural Channel (with Line 2 on right, 25% width - evenly spaced with Col 3) -->
      <div class="sp-tova-credit-col">
        <span class="sp-tova-hairline"></span>
      </div>

      <!-- Column 3: Sticky Anchored Narrative & Founder Quote (with Line 3 on right) -->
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

    // 2. "Total clarity from start to finish" Kinetic Line-Mask Reveal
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

    // 3. Continuous Scroll Parallax Float on Text Block (subtle dimensional drift)
    var textBlock = section.querySelector('#spTovaTextBlock');
    if (textBlock) {
      gsap.fromTo(textBlock,
        { y: 0 },
        {
          y: -40,
          ease: 'none',
          scrollTrigger: {
            trigger: section,
            start: 'top center',
            end: 'bottom top',
            scrub: 1.2
          }
        }
      );
    }

    // 4. Parallax Scrub on Media Image (Stefan & Marco portrait)
    var img = section.querySelector('#spTovaTeamImg');
    if (img) {
      gsap.fromTo(img,
        { yPercent: -10, scale: 1.05 },
        {
          yPercent: 10,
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

    // 5. Founder Quote Scroll Reveal & Gold Accent Hairline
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
    section_template = section_template.replace("__IMGPREFIX__", img_prefix)
    section_template = section_template.replace("__T1__", t1)
    section_template = section_template.replace("__T2__", t2)
    section_template = section_template.replace("__NARRATIVE__", narrative)
    section_template = section_template.replace("__QTEXT__", q_text)
    section_template = section_template.replace("__ROLE__", role)

    with open(path, "r", encoding="utf-8") as f:
        html = f.read()

    idx1 = html.find('id="spTotalClaritySection"')
    start = html.rfind('<section', 0, idx1)
    idx_script = html.find('id="sp-tova-editorial-parallax-script"')
    end = html.find('</script>', idx_script) + 9

    html = html[:start] + section_template + html[end:]
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Reverted {path} successfully!")

# English
revert_page(
    "",
    "SILVERPINE GROUP",
    "We believe building your dream home should be as rewarding as living in it. Our process is personal, transparent, and efficient.",
    "About Us",
    "Total clarity from",
    "start to finish",
    "From initial architectural vision and land acquisition to precision craftsmanship and handover, we manage every facet of development with meticulous attention to detail and unwavering Swiss standards.",
    "“Our capital is patient, our perspective generational, and our mandate uncompromising: to build sustainable value that compounds over decades.”",
    "Founder &amp; President"
)

# French
revert_page(
    "fr",
    "GROUPE SILVERPINE",
    "Nous croyons que bâtir votre résidence d'exception doit être une expérience aussi gratifiante que d'y vivre. Notre processus est personnel, transparent et rigoureux.",
    "À propos de nous",
    "Une clarté totale du",
    "début à la fin",
    "De la vision architecturale initiale et l'acquisition foncière jusqu'à l'artisanat de précision et la remise des clés, nous orchestrons chaque étape avec une exigence absolue et les plus hauts standards suisses.",
    "« Notre capital est patient, notre perspective générationnelle et notre mandat sans compromis : bâtir une valeur durable qui traverse les décennies. »",
    "Fondateur &amp; Président"
)

# German
revert_page(
    "de",
    "SILVERPINE-GRUPPE",
    "Wir glauben, dass der Bau Ihres Traumhauses genauso bereichernd sein sollte wie das Wohnen darin. Unser Prozess ist persönlich, transparent und effizient.",
    "Über uns",
    "Volle Transparenz von",
    "Anfang bis Ende",
    "Von der ersten architektonischen Vision und dem Baulandankauf bis hin zu meisterhafter Handwerkskunst und Schlüsselübergabe steuern wir jede Phase mit kompromissloser Präzision und Schweizer Qualitätsstandards.",
    "„Unser Kapital ist geduldig, unsere Perspektive generationenübergreifend und unser Anspruch kompromisslos: Wir schaffen bleibende Werte, die über Jahrzehnte Bestand haben.“",
    "Gründer &amp; Präsident"
)

