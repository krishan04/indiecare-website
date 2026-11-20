#!/usr/bin/env python3
"""
Add responsive overflow protection rules to css/indiecare-theme.css
"""

overflow_fixes = """

/* ==========================================================================
   MOBILE RESPONSIVE & HORIZONTAL OVERFLOW PROTECTION
   ========================================================================== */

html, body {
  overflow-x: hidden !important;
  max-width: 100% !important;
}

@media (max-width: 600px) {
  h1, .hero h1 {
    font-size: clamp(28px, 7.5vw, 36px) !important;
    line-height: 1.25 !important;
    word-break: normal !important;
  }
}

.problem-grid > * {
  min-width: 0 !important;
  max-width: 100% !important;
}

.need-visual-wrap {
  max-width: 100% !important;
  width: 100% !important;
}

.need-visual-wrap .photo-box {
  max-width: 100% !important;
  width: 100% !important;
  height: 260px !important;
  aspect-ratio: auto !important;
}

.training-carousel-wrapper {
  max-width: 100% !important;
  width: 100% !important;
  overflow: hidden !important;
}

.training-carousel-track {
  max-width: 100% !important;
}

.app-cta {
  max-width: 100% !important;
  overflow: hidden !important;
}

.app-cta img.app-shot {
  max-width: 100% !important;
  height: auto !important;
}
"""

with open('css/indiecare-theme.css', 'a', encoding='utf-8') as f:
    f.write(overflow_fixes)

print('Appended responsive overflow fixes to css/indiecare-theme.css!')
