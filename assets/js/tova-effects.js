document.addEventListener("DOMContentLoaded", function() {
    // Exclude header, offcanvas menu, carousels, and preloader completely from animation hiding
    const isExcluded = (el) => {
        return !!el.closest('header, .et-l--header, [class*="_tb_header"], [class*="_tb_footer"], [class*="offcanvas"], [class*="menu"], [class*="carousel"], [class*="swiper"], #silverpine-custom-preloader, [class*="sp-expand"], [class*="sp-scroll-showcase"], [class*="sp-tova-editorial"], [class*="amenity"]');
    };

    const observerOptions = {
        root: null,
        rootMargin: '0px 0px -5% 0px',
        threshold: 0.05
    };

    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('tova-in-view');
                observer.unobserve(entry.target); 
            }
        });
    }, observerOptions);

    const elementsToReveal = document.querySelectorAll('.et_pb_section:not([class*="_tb_header"]):not([class*="_tb_footer"]) .et_pb_row, .et_pb_section:not([class*="_tb_header"]):not([class*="_tb_footer"]) .et_pb_text, .et_pb_section:not([class*="_tb_header"]):not([class*="_tb_footer"]) .et_pb_image, .et_pb_section:not([class*="_tb_header"]):not([class*="_tb_footer"]) .et_pb_button_module_wrapper');
    
    elementsToReveal.forEach((el, index) => {
        if (isExcluded(el)) return;
        if (window.getComputedStyle(el).display === 'none') return;

        const rect = el.getBoundingClientRect();
        // If element is already in viewport on page load, mark it visible immediately
        if (rect.top < window.innerHeight && rect.bottom > 0) {
            el.classList.add('tova-in-view');
            return;
        }

        el.classList.add('tova-reveal');
        el.style.transitionDelay = ((index % 3) * 0.08) + 's';
        observer.observe(el);
    });
});
