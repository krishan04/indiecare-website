new_css = '''

/* ==========================================================================
   HOMEPAGE FULL REDESIGN STYLES (UI/UX Fundamentals & Micro-Interactions)
   ========================================================================== */

/* 1. Announcement Bar Polish */
.announcement-link {
  transition: all 0.25s ease;
}
.announcement-link:hover {
  text-shadow: 0 0 10px rgba(246, 203, 114, 0.45);
  transform: translateX(2px);
}

/* 2. Hero Live Proof Badge & Play Button */
.play-icon-circle {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 22px;
  height: 22px;
  border-radius: 50%;
  background: rgba(22, 134, 117, 0.15);
  color: var(--teal);
  font-size: 10px;
  margin-right: 6px;
  transition: all 0.25s ease;
}
.btn-outline:hover .play-icon-circle {
  background: var(--teal);
  color: #ffffff;
  transform: scale(1.1);
}

.hero-live-badge {
  position: absolute;
  bottom: 20px;
  left: 20px;
  background: rgba(16, 40, 49, 0.88);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(255, 255, 255, 0.16);
  border-radius: 99px;
  padding: 8px 16px;
  display: flex;
  align-items: center;
  gap: 10px;
  color: #ffffff;
  z-index: 4;
  box-shadow: 0 12px 28px rgba(0, 0, 0, 0.25);
  animation: chipFloat 5s ease-in-out infinite;
}

.live-badge-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #22c55e;
  box-shadow: 0 0 0 0 rgba(34, 197, 94, 0.7);
  animation: pulseGreen 2s infinite;
}

@keyframes pulseGreen {
  0% { box-shadow: 0 0 0 0 rgba(34, 197, 94, 0.7); }
  70% { box-shadow: 0 0 0 8px rgba(34, 197, 94, 0); }
  100% { box-shadow: 0 0 0 0 rgba(34, 197, 94, 0); }
}

.live-badge-text strong {
  display: block;
  font-size: 13.5px;
  font-weight: 700;
  line-height: 1.2;
}

.live-badge-text small {
  display: block;
  font-size: 10.5px;
  color: #94a3b8;
  letter-spacing: 0.02em;
}

/* 3. Trust Strip Kicker & Dividers */
.trust-kicker {
  text-align: center;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: #147766;
  margin-bottom: 24px;
}

.trust-divider {
  width: 1px;
  height: 38px;
  background: linear-gradient(180deg, transparent, #cde3d8, transparent);
}

.trust-item {
  transition: transform 0.25s ease;
}
.trust-item:hover {
  transform: translateY(-2px);
}

/* 4. Problem & Need Matrix Severity Cards */
.problem-cards-stack {
  display: flex;
  flex-direction: column;
  gap: 16px;
  margin-top: 24px;
}

.problem-card {
  background: #ffffff;
  border: 1px solid #e2ece7;
  border-radius: 16px;
  padding: 18px 20px;
  display: flex;
  gap: 16px;
  align-items: flex-start;
  box-shadow: 0 4px 14px rgba(18, 59, 53, 0.04);
  transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
}

.problem-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 10px 24px rgba(18, 59, 53, 0.08);
  border-color: #cbd5e1;
}

.problem-icon-well {
  width: 40px;
  height: 40px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  flex-shrink: 0;
}

.problem-icon-well.amber { background: #fef3c7; }
.problem-icon-well.indigo { background: #e0e7ff; }
.problem-icon-well.teal { background: #ccfbf1; }

.problem-card-top {
  display: flex;
  flex-direction: column;
  gap: 4px;
  margin-bottom: 6px;
}

.problem-severity-badge {
  font-size: 10px;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  padding: 2px 8px;
  border-radius: 99px;
  align-self: flex-start;
}

.problem-severity-badge.amber { background: #fffbeb; color: #b45309; border: 1px solid #fde68a; }
.problem-severity-badge.indigo { background: #eef2ff; color: #4338ca; border: 1px solid #c7d2fe; }
.problem-severity-badge.teal { background: #f0fdfa; color: #0f766e; border: 1px solid #99f6e4; }

.problem-card-body strong {
  font-size: 15px;
  color: var(--ink);
  font-weight: 700;
}

.problem-card-body p {
  font-size: 13.5px;
  color: #64748b;
  margin: 0;
  line-height: 1.5;
}

/* 5. Stakeholder Solutions Cards */
.stakeholder-card {
  position: relative;
  overflow: hidden;
  border-radius: 20px !important;
  border: 1px solid #e2ece7 !important;
  background: #ffffff !important;
  padding: 28px 24px !important;
  display: flex !important;
  flex-direction: column !important;
  justify-content: space-between !important;
  transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.stakeholder-card::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
}

.stakeholder-card.municipal::before { background: #0f766e; }
.stakeholder-card.corporate::before { background: #1e3a8a; }
.stakeholder-card.ngo::before { background: #15803d; }
.stakeholder-card.caregiver::before { background: #b45309; }

.stakeholder-card:hover {
  transform: translateY(-5px) !important;
  box-shadow: 0 16px 36px rgba(18, 59, 53, 0.1) !important;
}

.solution-card-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 14px;
}

.sector-pill {
  font-size: 10px;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  padding: 3px 9px;
  border-radius: 99px;
}

.sector-pill.municipal { background: #ccfbf1; color: #0f766e; }
.sector-pill.corporate { background: #dbeafe; color: #1e40af; }
.sector-pill.ngo { background: #dcfce7; color: #166534; }
.sector-pill.caregiver { background: #fef3c7; color: #92400e; }

.stakeholder-bullets {
  list-style: none;
  padding: 0;
  margin: 16px 0 20px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.stakeholder-bullets li {
  font-size: 13px;
  color: #475569;
  line-height: 1.45;
  position: relative;
  padding-left: 18px;
}

.stakeholder-bullets li::before {
  content: "•";
  color: var(--teal);
  position: absolute;
  left: 4px;
  font-size: 16px;
  line-height: 1;
}

.stakeholder-link {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: var(--teal);
  font-weight: 700;
  font-size: 13.5px;
  transition: gap 0.2s ease;
}

.stakeholder-card:hover .stakeholder-link {
  gap: 10px;
}

/* 6. Structured Feeding Protocol Chips & Photo Overlays */
.feeding-chips-row {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
  margin-top: 18px;
}

.feeding-chip {
  font-size: 11.5px;
  font-weight: 700;
  color: #0f766e;
  background: #f0fdfa;
  border: 1px solid #ccfbf1;
  padding: 5px 12px;
  border-radius: 99px;
}

.feeding-photo-card {
  position: relative;
  border-radius: 18px;
  overflow: hidden;
  box-shadow: 0 8px 24px rgba(18, 59, 53, 0.08);
}

.feeding-photo-card img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.4s ease;
  display: block;
}

.feeding-photo-card:hover img {
  transform: scale(1.04);
}

.feeding-photo-badge {
  position: absolute;
  bottom: 12px;
  left: 12px;
  right: 12px;
  background: rgba(16, 40, 49, 0.88);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  color: #ffffff;
  font-size: 11px;
  font-weight: 700;
  padding: 6px 12px;
  border-radius: 8px;
  text-align: center;
}

/* 7. Instant Search Filter in FAQ */
.faq-search-box {
  position: relative;
  max-width: 620px;
  margin: 24px auto 36px;
}

.faq-search-icon {
  position: absolute;
  left: 16px;
  top: 50%;
  transform: translateY(-50%);
  width: 18px;
  height: 18px;
  color: #94a3b8;
  pointer-events: none;
}

#faq-search {
  width: 100%;
  padding: 14px 44px 14px 46px;
  font-size: 14.5px;
  border: 1.5px solid #d1e2da;
  border-radius: 99px;
  background: #ffffff;
  color: var(--ink);
  outline: none;
  transition: all 0.25s ease;
  box-shadow: 0 4px 16px rgba(18, 59, 53, 0.04);
}

#faq-search:focus {
  border-color: var(--teal);
  box-shadow: 0 0 0 4px rgba(22, 134, 117, 0.15);
}

.faq-clear-btn {
  position: absolute;
  right: 16px;
  top: 50%;
  transform: translateY(-50%);
  border: none;
  background: #e2e8f0;
  color: #475569;
  width: 22px;
  height: 22px;
  border-radius: 50%;
  font-size: 12px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background 0.2s;
}

.faq-clear-btn:hover {
  background: #cbd5e1;
}

/* 8. Conversion CTA & Privacy Reassurance */
.btn-whatsapp {
  background: #25d366;
  color: #ffffff !important;
  font-weight: 700;
  padding: 12px 22px;
  border-radius: 99px;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  transition: all 0.25s ease;
  text-decoration: none;
}

.btn-whatsapp:hover {
  background: #20ba5a;
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(37, 211, 102, 0.3);
}

.privacy-reassurance {
  margin-top: 18px;
  font-size: 12px;
  color: #64748b;
  display: flex;
  align-items: center;
  gap: 6px;
}

/* 9. Back to Top Button */
.back-to-top-btn {
  background: rgba(255, 255, 255, 0.1);
  color: #b0eadd;
  border: 1px solid rgba(255, 255, 255, 0.2);
  padding: 6px 14px;
  border-radius: 99px;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.25s ease;
}

.back-to-top-btn:hover {
  background: var(--teal);
  color: #ffffff;
  border-color: var(--teal);
  transform: translateY(-2px);
}

/* 10. Responsive Timeline & Mobile Overflows Safeguard */
@media (max-width: 900px) {
  .trust-row {
    flex-direction: column;
    gap: 18px;
  }
  .trust-divider {
    display: none;
  }
}

@media (max-width: 600px) {
  .hero-live-badge {
    bottom: 12px;
    left: 12px;
    padding: 6px 12px;
  }
  .hero-live-badge strong {
    font-size: 12px;
  }
  .hero-live-badge small {
    font-size: 9.5px;
  }
  .problem-card {
    padding: 14px 16px;
  }
}
'''

with open('css/indiecare-theme.css', 'r', encoding='utf-8') as f:
    css = f.read()

with open('css/indiecare-theme.css', 'w', encoding='utf-8') as f:
    f.write(css + new_css)

print("Appended new homepage redesign styles to css/indiecare-theme.css!")
