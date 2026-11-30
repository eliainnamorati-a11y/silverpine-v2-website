import re

with open('build_legacy_v3.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Update Menu Nav Link typography & spacing in CSS
# Replace old font-size and gap
old_menu_css = """.sp-menu-nav-list {
  list-style: none !important;
  padding: 0 !important;
  margin: 0 !important;
  display: flex !important;
  flex-direction: column !important;
  gap: clamp(14px, 2.2vh, 26px) !important;
}

/* Springs hover dimming interaction */
.sp-menu-nav-list:hover .sp-menu-nav-link {
  opacity: 0.28 !important;
}

.sp-menu-nav-item:hover .sp-menu-nav-link {
  opacity: 1 !important;
  color: #ffffff !important;
  transform: translateX(10px) !important;
}

.sp-menu-nav-item {
  position: relative !important;
}

.sp-menu-nav-link {
  display: inline-block !important;
  font-family: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", Georgia, serif !important;
  font-size: clamp(30px, 3.8vw, 52px) !important;
  font-weight: 300 !important;
  letter-spacing: -0.015em !important;
  line-height: 1.15 !important;
  color: #e5e2dc !important;
  text-decoration: none !important;
  opacity: 1 !important;
  transition: opacity 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99), color 0.3s ease, transform 0.35s cubic-bezier(0.2, 0, 0, 1) !important;
}"""

new_menu_css = """.sp-menu-nav-list {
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
}"""

code = code.replace(old_menu_css, new_menu_css)

# Also update left column padding so the menu links are nicely centered
code = code.replace(
    "padding: 80px clamp(24px, 5vw, 80px) 40px !important;",
    "padding: 100px clamp(32px, 6vw, 100px) 40px !important;"
)

# 2. Update Showcase Image (under Shaping exceptional living) to be smaller and perfectly aligned
old_showcase_css = """.sp-showcase-image-wrap {
  width: 100% !important;
  height: clamp(360px, 44vw, 580px) !important;
  overflow: hidden !important;
  border-radius: 4px !important;
  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.08) !important;
  position: relative !important;
}"""

new_showcase_css = """.sp-showcase-image-wrap {
  width: 100% !important;
  height: clamp(280px, 30vw, 420px) !important;
  overflow: hidden !important;
  border-radius: 3px !important;
  box-shadow: 0 14px 36px rgba(0, 0, 0, 0.06) !important;
  position: relative !important;
}"""

code = code.replace(old_showcase_css, new_showcase_css)

with open('build_legacy_v3.py', 'w', encoding='utf-8') as f:
    f.write(code)

print("Updated build_legacy_v3.py with compact Springs typography and smaller showcase image.")
