#!/usr/bin/env python3
"""
Append CSS styles for the 9 Redesigned Sections to css/indiecare-theme.css
"""

redesign_css = """

/* ==========================================================================
   COMPREHENSIVE 9-SECTION HOMEPAGE REDESIGN STYLES
   ========================================================================== */

/* 1. SECTION 03: Institutional Trust Strip */
.trust-row-wrapper {
  margin-top: 18px;
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
  padding: 18px 0;
}

.trust-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
}

.trust-item {
  display: flex;
  align-items: center;
  gap: 16px;
  flex: 1;
}

.trust-divider {
  width: 1px;
  height: 44px;
  background: var(--line);
  flex-shrink: 0;
}

@media (max-width: 768px) {
  .trust-row {
    overflow-x: auto;
    scroll-snap-type: x mandatory;
    -webkit-overflow-scrolling: touch;
    padding-bottom: 6px;
    gap: 14px;
  }
  .trust-item {
    flex: 0 0 auto;
    scroll-snap-align: start;
    background: #ffffff;
    border: 1px solid var(--line);
    border-radius: var(--radius-sm);
    padding: 10px 14px;
  }
  .trust-divider {
    display: none;
  }
}

/* 2. SECTION 04: Problem & Need Matrix (Tighter spatial rhythm) */
.problem-section {
  padding-top: 48px;
  padding-bottom: 48px;
}

.problem-grid {
  display: grid;
  grid-template-columns: 0.85fr 1.15fr;
  gap: 36px;
  align-items: center;
}

.need-visual-wrap .photo-box {
  height: 440px;
  border-radius: var(--radius-md);
  overflow: hidden;
  position: relative;
  box-shadow: 0 16px 36px rgba(16, 40, 49, 0.1);
}

.need-visual-wrap .photo-box img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.problem-intro-desc {
  font-size: 15px;
  line-height: 1.6;
  color: var(--muted);
  margin: 12px 0 20px;
}

.problem-cards-stack {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.problem-card {
  padding: 14px 16px;
  background: #ffffff;
  border: 1px solid #d9ebe2;
  border-radius: var(--radius-sm);
  display: flex;
  gap: 14px;
  align-items: flex-start;
  transition: transform 0.2s, box-shadow 0.2s;
}

.problem-card:hover {
  transform: translateX(4px);
  box-shadow: 0 8px 20px rgba(16, 40, 49, 0.06);
}

@media (max-width: 768px) {
  .problem-grid {
    grid-template-columns: 1fr;
    gap: 24px;
  }
  .need-visual-wrap .photo-box {
    height: 280px;
  }
}

/* 3. SECTION 05: Platform Timer Progress Indicator */
.platform-timer-wrap {
  margin-top: 24px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.platform-timer-track {
  width: 100%;
  max-width: 320px;
  height: 4px;
  background: rgba(22, 134, 117, 0.18);
  border-radius: 99px;
  overflow: hidden;
}

.platform-timer-fill {
  height: 100%;
  width: 0%;
  background: var(--teal);
  border-radius: 99px;
}

.platform-timer-label {
  font-size: 11.5px;
  color: #3d786d;
  font-weight: 600;
}

/* 4. SECTION 06: Stakeholder Solutions Hub */
.solutions-hub {
  display: flex;
  flex-direction: column;
  gap: 32px;
}

.solution-grid-4 {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}

.solutions-footer-banner {
  background: linear-gradient(135deg, #f0fdf4 0%, #ecfdf5 100%);
  border: 1px solid #cceade;
  border-radius: var(--radius-md);
  padding: 24px 28px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
  box-shadow: 0 10px 26px rgba(22, 134, 117, 0.05);
}

.solutions-banner-msg {
  display: flex;
  flex-direction: column;
  gap: 4px;
  max-width: 680px;
}

.solutions-banner-msg strong {
  font-size: 17px;
  color: var(--ink);
}

.solutions-banner-msg span {
  font-size: 13.5px;
  color: var(--muted);
  line-height: 1.5;
}

.solutions-banner-actions {
  display: flex;
  gap: 12px;
  align-items: center;
  flex-shrink: 0;
  flex-wrap: wrap;
}

@media (max-width: 1024px) {
  .solution-grid-4 {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .solution-grid-4 {
    grid-template-columns: 1fr;
  }
  .solutions-footer-banner {
    flex-direction: column;
    align-items: flex-start;
  }
  .solutions-banner-actions {
    width: 100%;
  }
  .solutions-banner-actions .btn {
    width: 100%;
    text-align: center;
  }
}

/* 5. SECTION 07: Implementation Process (5-Step Framework) */
.process-hub {
  background: linear-gradient(145deg, #f8faf9 0%, #edf7f2 100%);
  border: 1px solid #dceee5;
  border-radius: var(--radius-lg);
  padding: 44px 36px;
}

.process-steps-track {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 14px;
  margin-top: 36px;
}

.process-step-card {
  background: #ffffff;
  border: 1px solid #d4ebe0;
  border-radius: var(--radius-md);
  padding: 20px 16px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  text-decoration: none;
  color: inherit;
  transition: transform 0.25s, box-shadow 0.25s, border-color 0.25s;
  box-shadow: 0 6px 18px rgba(16, 40, 49, 0.03);
}

.process-step-card:hover {
  transform: translateY(-4px);
  border-color: var(--teal);
  box-shadow: 0 14px 28px rgba(22, 134, 117, 0.12);
}

.step-num-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: #e6f6f0;
  color: var(--teal);
  font-weight: 800;
  font-size: 13px;
}

.step-content strong {
  display: block;
  font-size: 15px;
  color: var(--ink);
  margin-bottom: 6px;
  line-height: 1.35;
}

.step-content p {
  font-size: 12.5px;
  color: var(--muted);
  line-height: 1.5;
  margin: 0 0 10px;
}

.step-deliverable {
  font-size: 11px;
  font-weight: 700;
  color: var(--teal);
  background: #f0fdfa;
  padding: 3px 8px;
  border-radius: 99px;
  border: 1px solid #ccfbf1;
  display: inline-block;
}

@media (max-width: 992px) {
  .process-steps-track {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 580px) {
  .process-steps-track {
    grid-template-columns: 1fr;
  }
}

/* 6. SECTION 08: Impact Metrics (Spacious 4-Card Grid) */
.impact-section {
  padding-top: 54px;
  padding-bottom: 54px;
}

.impact-metrics-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-top: 36px;
}

.impact-metric-card {
  background: #ffffff;
  border: 1px solid #d5ebe1;
  border-radius: var(--radius-md);
  padding: 26px 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  box-shadow: 0 8px 24px rgba(16, 40, 49, 0.04);
  transition: transform 0.25s, box-shadow 0.25s, border-color 0.25s;
}

.impact-metric-card:hover {
  transform: translateY(-3px);
  border-color: #9fe2cd;
  box-shadow: 0 16px 36px rgba(22, 134, 117, 0.1);
}

.metric-top-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.metric-badge-pill {
  font-size: 10.5px;
  font-weight: 700;
  padding: 3px 8px;
  border-radius: 99px;
}

.metric-badge-pill.teal { background: #f0fdfa; color: #0f766e; border: 1px solid #99f6e4; }
.metric-badge-pill.emerald { background: #ecfdf5; color: #047857; border: 1px solid #a7f3d0; }
.metric-badge-pill.indigo { background: #eef2ff; color: #4338ca; border: 1px solid #c7d2fe; }
.metric-badge-pill.amber { background: #fffbeb; color: #b45309; border: 1px solid #fde68a; }

.metric-large-number {
  font-size: clamp(34px, 3.2vw, 46px);
  font-weight: 800;
  color: var(--ink);
  font-family: var(--serif);
  line-height: 1.1;
}

.impact-metric-card strong {
  font-size: 15px;
  color: var(--ink);
}

.impact-metric-card p {
  font-size: 12.5px;
  color: var(--muted);
  line-height: 1.5;
  margin: 0;
}

.impact-actions-center {
  display: flex;
  gap: 14px;
  justify-content: center;
  align-items: center;
  margin-top: 36px;
  flex-wrap: wrap;
}

@media (max-width: 992px) {
  .impact-metrics-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 580px) {
  .impact-metrics-grid {
    grid-template-columns: 1fr;
  }
}

/* 7. SECTION 09: Training Reels Carousel (Single row header, 9:16 slider) */
.training-head-row {
  margin-bottom: 24px;
}

.training-carousel-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin: 32px 0 16px;
  gap: 16px;
  flex-wrap: wrap;
}

.carousel-title-meta strong {
  display: block;
  font-size: 15px;
  color: #c9e9dc;
}

.carousel-title-meta small {
  font-size: 12px;
  color: #8da49f;
}

.carousel-nav-arrows {
  display: flex;
  gap: 8px;
}

.carousel-arrow-btn {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  border: 1px solid #2e6b62;
  background: #07171b;
  color: #b0eadd;
  font-size: 22px;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
  user-select: none;
}

.carousel-arrow-btn:hover {
  background: var(--teal);
  color: #fff;
  border-color: var(--teal);
}

.training-carousel-wrapper {
  overflow: hidden;
  position: relative;
}

.training-carousel-track {
  display: flex;
  gap: 16px;
  overflow-x: auto;
  scroll-snap-type: x mandatory;
  scroll-behavior: smooth;
  -webkit-overflow-scrolling: touch;
  padding-bottom: 14px;
}

.training-carousel-track::-webkit-scrollbar {
  height: 6px;
}

.training-carousel-track::-webkit-scrollbar-track {
  background: rgba(255, 255, 255, 0.05);
  border-radius: 99px;
}

.training-carousel-track::-webkit-scrollbar-thumb {
  background: #2e6b62;
  border-radius: 99px;
}

.training-carousel-track .training-card {
  flex: 0 0 270px;
  scroll-snap-align: start;
}

/* 8. SECTION 10: Structured Feeding Drives (Own Section + Legible Cards) */
.feeding-section {
  padding-top: 54px;
  padding-bottom: 54px;
}

.feeding-cards-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
  margin-top: 36px;
}

.feeding-card {
  background: #ffffff;
  border: 1px solid #d5ebe1;
  border-radius: var(--radius-md);
  overflow: hidden;
  box-shadow: 0 10px 28px rgba(16, 40, 49, 0.05);
  display: flex;
  flex-direction: column;
  transition: transform 0.25s, box-shadow 0.25s;
}

.feeding-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 16px 36px rgba(22, 134, 117, 0.12);
  border-color: #9fe2cd;
}

.feeding-card-img {
  height: 220px;
  position: relative;
  overflow: hidden;
}

.feeding-card-img img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.6s ease;
}

.feeding-card:hover .feeding-card-img img {
  transform: scale(1.04);
}

.feeding-card-tray {
  padding: 22px 20px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  flex-grow: 1;
  background: #ffffff;
}

.feeding-card-tray h3 {
  font-size: 17px;
  font-weight: 700;
  color: var(--ink);
  margin: 0;
  line-height: 1.35;
}

.feeding-card-tray p {
  font-size: 13.5px;
  color: var(--muted);
  margin: 0;
  line-height: 1.55;
}

@media (max-width: 900px) {
  .feeding-cards-grid {
    grid-template-columns: 1fr;
  }
}

/* 9. SECTION 11: Institutional Milestones (Highlighted & Elevated) */
.milestones-section {
  padding-top: 54px;
  padding-bottom: 54px;
}

.milestones-highlight-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 22px;
  margin-top: 36px;
}

.milestone-highlight-card {
  background: #ffffff;
  border: 2px solid #d4ece0;
  border-radius: var(--radius-md);
  padding: 28px 22px;
  display: flex;
  flex-direction: column;
  gap: 14px;
  text-decoration: none;
  color: inherit;
  transition: all 0.28s ease;
  position: relative;
  box-shadow: 0 10px 28px rgba(16, 40, 49, 0.04);
}

.milestone-highlight-card:hover {
  transform: translateY(-5px);
  border-color: var(--teal);
  box-shadow: 0 18px 40px rgba(22, 134, 117, 0.16);
}

.milestone-card-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.milestone-badge {
  font-size: 10.5px;
  font-weight: 700;
  padding: 3px 8px;
  border-radius: 99px;
}

.milestone-badge.municipal { background: #f0fdfa; color: #0f766e; border: 1px solid #99f6e4; }
.milestone-badge.tech { background: #eef2ff; color: #4338ca; border: 1px solid #c7d2fe; }
.milestone-badge.health { background: #ecfdf5; color: #047857; border: 1px solid #a7f3d0; }

.milestone-year {
  font-size: 11px;
  font-weight: 700;
  color: var(--muted);
}

.milestone-seal {
  width: 58px;
  height: 58px;
  border-radius: 12px;
  background: #f0fdf9;
  border: 1px solid #c9ecdd;
  display: grid;
  place-items: center;
  padding: 6px;
}

.milestone-seal img {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
}

.milestone-highlight-card h3 {
  font-size: 17px;
  font-weight: 700;
  color: var(--ink);
  line-height: 1.35;
  margin: 0;
}

.milestone-highlight-card p {
  font-size: 13.5px;
  color: var(--muted);
  line-height: 1.55;
  margin: 0;
  flex-grow: 1;
}

.milestone-deliverable {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 12px;
  border-top: 1px solid #e3f2ea;
  font-size: 12px;
  font-weight: 700;
  color: var(--teal);
}

.milestone-deliverable .arrow-icon {
  font-size: 14px;
  transition: transform 0.2s;
}

.milestone-highlight-card:hover .milestone-deliverable .arrow-icon {
  transform: translate(2px, -2px);
}

@media (max-width: 900px) {
  .milestones-highlight-grid {
    grid-template-columns: 1fr;
  }
}
"""

with open('css/indiecare-theme.css', 'a', encoding='utf-8') as f:
    f.write(redesign_css)

print('Successfully appended comprehensive redesign styles to css/indiecare-theme.css!')
