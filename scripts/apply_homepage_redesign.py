import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Announcement Bar: Add paw icon
html = html.replace(
    '<span class="announcement-pill">Adoption Drive</span>',
    '<span class="announcement-pill">🐾 Adoption Drive</span>'
)

# 2. Hero Section: Add Floating Live Proof Stat Pill and Play Icon
if '<span class="play-icon-circle">' not in html:
    html = html.replace(
        '<button type="button" class="btn btn-outline" id="open-story">▶ &nbsp; Watch the story</button>',
        '<button type="button" class="btn btn-outline" id="open-story"><span class="play-icon-circle">▶</span> Watch Field Story</button>'
    )

if 'hero-live-badge' not in html:
    old_video_end = '<div class="video-caption">One Photo. Better Care.</div>\n            <div class="video-time">▶ Watch Film</div>\n          </div>'
    new_video_end = '''<div class="video-caption">One Photo. Better Care.</div>
            <div class="video-time">▶ Watch Film</div>
            <!-- Floating Live Proof Stat Pill -->
            <div class="hero-live-badge">
              <span class="live-badge-dot"></span>
              <div class="live-badge-text">
                <strong>25,000+</strong>
                <small>Biometric Dog IDs Active</small>
              </div>
            </div>
          </div>'''
    html = html.replace(old_video_end, new_video_end)

# 3. Problem / Need section redesign with severity cards
pos_prob_start = html.find('<!-- Problem / Need -->')
pos_prob_end = html.find('<!-- Platform Showcase: Just One Photo -->')
if pos_prob_start != -1 and pos_prob_end != -1:
    new_problem = '''<!-- Problem / Need -->
    <section class="section problem-section">
      <div class="container problem-grid">
        <div class="need-visual-wrap reveal">
          <div class="photo-box">
            <img
              src="https://indiecare.ai/wp-content/uploads/2026/02/WhatsApp-Image-2026-02-07-at-9.07.37-AM-1-1-700x700.jpeg"
              alt="Community dog receiving structured veterinary care" loading="lazy">
            <div class="need-floating-badge">
              <span class="pulse-dot"></span>
              <span>Field Welfare · Structured Care</span>
            </div>
          </div>
        </div>
        <div class="problem-copy reveal">
          <p class="eyebrow">The Challenge &amp; Need</p>
          <h2>From scattered efforts to structured management.</h2>
          <p>Stray dogs are an integral part of India's cities and industrial hubs. What communities need is not just fragmented compassion, but an auditable, scientific One Health approach bringing citizens, local bodies, and vet teams together.</p>
          
          <div class="problem-cards-stack">
            <div class="problem-card">
              <div class="problem-icon-well amber">⚠️</div>
              <div class="problem-card-body">
                <div class="problem-card-top">
                  <span class="problem-severity-badge amber">Public Safety Risk</span>
                  <strong>Territorial Conflict &amp; Bite Incidents</strong>
                </div>
                <p>Absence of feeding zoning and behavioral conditioning leads to avoidable friction with workers, residents, and children.</p>
              </div>
            </div>

            <div class="problem-card">
              <div class="problem-icon-well indigo">🔄</div>
              <div class="problem-card-body">
                <div class="problem-card-top">
                  <span class="problem-severity-badge indigo">Resource Duplication</span>
                  <strong>Uncoordinated Welfare &amp; Feeding</strong>
                </div>
                <p>Well-intentioned groups operate without shared schedules, causing unpredictable pack congregation and food waste.</p>
              </div>
            </div>

            <div class="problem-card">
              <div class="problem-icon-well teal">📋</div>
              <div class="problem-card-body">
                <div class="problem-card-top">
                  <span class="problem-severity-badge teal">Data &amp; Audit Gap</span>
                  <strong>Absence of Verifiable Health Records</strong>
                </div>
                <p>Without biometric identity, cities cannot verify ABC sterilization coverage or rabies vaccination immunity at scale.</p>
              </div>
            </div>
          </div>

          <div style="margin-top: 24px;">
            <a class="btn btn-primary" href="about-us/">About IndieCare Framework <span class="arrow">→</span></a>
          </div>
        </div>
      </div>
    </section>

    '''
    html = html[:pos_prob_start] + new_problem + html[pos_prob_end:]
    print("Replaced Problem section!")

# 4. Stakeholder Solutions Hub
pos_sol_start = html.find('<div class="solution-grid">')
pos_sol_end = html.find('</div>\n      </div>\n    </section>\n\n    <!-- Process -->')
if pos_sol_start != -1 and pos_sol_end != -1:
    new_solutions = '''<div class="solution-grid">
          <!-- Card 1: Municipal Bodies -->
          <a class="solution-card stakeholder-card municipal reveal" href="governments-corporations/">
            <div>
              <div class="solution-card-top">
                <span class="sector-pill municipal">Local Governance</span>
                <div class="solution-icon municipal">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="22" x2="21" y2="22" /><line x1="6" y1="18" x2="6" y2="11" /><line x1="10" y1="18" x2="10" y2="11" /><line x1="14" y1="18" x2="14" y2="11" /><line x1="18" y1="18" x2="18" y2="11" /><polygon points="12 2 20 7 4 7" /></svg>
                </div>
              </div>
              <h3>Municipal Bodies</h3>
              <p>Data-driven, scalable dog management for local authorities.</p>
              <ul class="stakeholder-bullets">
                <li>Ward-level biometric enumeration &amp; density heatmaps</li>
                <li>Verifiable ABC sterilization audit tracking</li>
                <li>Citizen dispute &amp; bite grievance de-escalation</li>
              </ul>
            </div>
            <span class="stakeholder-link">Explore municipal framework <span class="arrow">→</span></span>
          </a>

          <!-- Card 2: Corporates & Campuses -->
          <a class="solution-card stakeholder-card corporate reveal" href="corporates-industries-campuses/">
            <div>
              <div class="solution-card-top">
                <span class="sector-pill corporate">Workforce &amp; Site Safety</span>
                <div class="solution-icon corporate">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2" ry="2" /><path d="M9 22v-4h6v4" /><path d="M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01" /></svg>
                </div>
              </div>
              <h3>Corporates &amp; Campuses</h3>
              <p>Safe, humane and compliant industrial sites and educational hubs.</p>
              <ul class="stakeholder-bullets">
                <li>Zero-bite incident protocols for factories &amp; plants</li>
                <li>Designated feeding corridors away from operational gates</li>
                <li>Campus peaceful coexistence &amp; compliance assurance</li>
              </ul>
            </div>
            <span class="stakeholder-link">Explore campus solutions <span class="arrow">→</span></span>
          </a>

          <!-- Card 3: NGOs & Shelters -->
          <a class="solution-card stakeholder-card ngo reveal" href="ngos-dog-shelters/">
            <div>
              <div class="solution-card-top">
                <span class="sector-pill ngo">Shelters &amp; Rescues</span>
                <div class="solution-icon ngo">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z" /><path d="M9 22V12h6v10" /></svg>
                </div>
              </div>
              <h3>NGOs &amp; Shelters</h3>
              <p>Auditable digital records, rescue coordination, and care tracking.</p>
              <ul class="stakeholder-bullets">
                <li>Centralized animal admission and digital health cards</li>
                <li>Anti-rabies cold chain &amp; post-op recovery logs</li>
                <li>Adoption matching and foster tracking network</li>
              </ul>
            </div>
            <span class="stakeholder-link">Explore shelter tools <span class="arrow">→</span></span>
          </a>

          <!-- Card 4: Caregivers & Vet Teams -->
          <a class="solution-card stakeholder-card caregiver reveal" href="animal-caregivers/">
            <div>
              <div class="solution-card-top">
                <span class="sector-pill caregiver">Grassroots Welfare</span>
                <div class="solution-icon caregiver">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 12h-4l-3 9L9 3l-3 9H2" /></svg>
                </div>
              </div>
              <h3>Caregivers &amp; Vet Teams</h3>
              <p>Feeding logs, incident alerts, and clinical record management.</p>
              <ul class="stakeholder-bullets">
                <li>Mobile feeding route logs &amp; dog identity tagging</li>
                <li>One-click SOS incident reporting and triage alerts</li>
                <li>Community guardian verification &amp; legal backing</li>
              </ul>
            </div>
            <span class="stakeholder-link">Explore caregiver &amp; vet tools <span class="arrow">→</span></span>
          </a>
        </div>'''
    html = html[:pos_sol_start] + new_solutions + html[pos_sol_end + len('</div>'):]
    print("Replaced Stakeholder Solutions!")

# 5. Structured Feeding Drives Section
pos_feed_start = html.find('<!-- Feeding Section -->')
pos_feed_end = html.find('</div>\n      </div>\n    </section>\n\n\n\n    <!-- Insights -->')
if pos_feed_start != -1 and pos_feed_end != -1:
    new_feeding = '''<!-- Feeding Section -->
        <div class="feeding">
          <div class="feeding-copy">
            <p class="eyebrow">Humane Nutrition Protocols</p>
            <h2>Structured Feeding Drives That Go Beyond Nourishment</h2>
            <p>When stray dogs are left to scavenge on spicy leftovers or garbage dumps, malnutrition and territorial aggression surge. By delivering nutritionally balanced, scheduled meals at designated feeding corridors, IndieCare AI calms canine arousal, prevents bite incidents, and builds peaceful trust between community dogs and residents.</p>
            <div class="feeding-chips-row">
              <span class="feeding-chip">✓ Conflict Reduction</span>
              <span class="feeding-chip">✓ Designated Feeding Zones</span>
              <span class="feeding-chip">✓ Digestible Balanced Meals</span>
            </div>
          </div>
          <div class="feeding-images reveal">
            <div class="feeding-photo-card">
              <img
                src="https://indiecare.ai/wp-content/uploads/2026/02/WhatsApp-Image-2026-02-07-at-9.07.37-AM-1-1-700x700.jpeg"
                alt="Community dog feeding at designated zone" loading="lazy">
              <span class="feeding-photo-badge">📍 Designated Feeding Zones</span>
            </div>
            <div class="feeding-photo-card">
              <img
                src="https://indiecare.ai/wp-content/uploads/2026/02/WhatsApp-Image-2026-02-07-at-9.07.36-AM-2-700x700.jpeg"
                alt="Community dogs receiving balanced meals" loading="lazy">
              <span class="feeding-photo-badge">🍲 Balanced Nutritional Meals</span>
            </div>
            <div class="feeding-photo-card">
              <img
                src="https://indiecare.ai/wp-content/uploads/2026/02/WhatsApp-Image-2026-02-07-at-9.07.37-AM-4-700x700.jpeg"
                alt="Caregiver building trust with community pack" loading="lazy">
              <span class="feeding-photo-badge">🤝 Human-Dog Trust Building</span>
            </div>
          </div>
        </div>'''
    html = html[:pos_feed_start] + new_feeding + html[pos_feed_end + len('</div>'):]
    print("Replaced Structured Feeding section!")

# 6. FAQ Instant Search Filter
old_faq_tag = '<section class="section faq">\n      <div class="container faq-wrap">\n        <p class="eyebrow">Learn more from</p>\n        <h2>Frequently asked questions.</h2>'
new_faq_tag = '''<section class="section faq" id="faq">
      <div class="container faq-wrap">
        <p class="eyebrow">Comprehensive Answers</p>
        <h2>Frequently asked questions.</h2>
        <!-- Instant FAQ Search Filter -->
        <div class="faq-search-box">
          <svg class="faq-search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <input type="text" id="faq-search" placeholder="Type a keyword to filter FAQs (e.g. food, cost, NGO, app, sterilization)..." aria-label="Search FAQs">
          <button type="button" id="faq-clear" class="faq-clear-btn" style="display:none;" aria-label="Clear search">✕</button>
        </div>'''
if old_faq_tag in html:
    html = html.replace(old_faq_tag, new_faq_tag)
    print("Added FAQ search filter!")

# 7. Contact CTA: Add Privacy Guarantee and Direct WhatsApp Connect
pos_cont_start = html.find('<div class="contact-grid">')
pos_cont_end = html.find('<form class="contact-form"')
if pos_cont_start != -1 and pos_cont_end != -1:
    new_contact_left = '''<div class="contact-grid">
          <div>
            <p class="eyebrow">Let's collaborate</p>
            <div class="contact-heading">Let's <span>connect.</span></div>
            <p class="contact-copy">How can we help your municipality, campus, or industrial facility manage stray dogs scientifically? Request a priority callback or message our operations desk directly.</p>
            <div style="display: flex; gap: 12px; flex-wrap: wrap; margin-top: 18px;">
              <a class="btn btn-whatsapp" href="https://wa.me/919004843851" target="_blank" rel="noopener noreferrer">💬 Chat on WhatsApp</a>
              <a class="btn btn-outline" href="mailto:support@indiecare.ai">✉ Write to us</a>
            </div>
            <div class="privacy-reassurance">
              <span>🔒 100% Privacy Protected · Zero Commercial Spam</span>
            </div>
          </div>
          '''
    html = html[:pos_cont_start] + new_contact_left + html[pos_cont_end:]
    print("Replaced Contact left column!")

# 8. Footer: Add "Back to Top" Button
old_fb = '<div class="footer-bottom">\n        <div>© 2026 IndieCare AI Solutions Private Limited. All rights reserved.</div>\n        <div style="display: flex; gap: 20px;">\n          <a href="privacy-policy/" style="color: #a1b5b0;">Privacy Policy</a>\n          <a href="terms-and-conditions/" style="color: #a1b5b0;">Terms & Conditions</a>\n        </div>\n      </div>'
new_fb = '''<div class="footer-bottom">
        <div>© 2026 IndieCare AI Solutions Private Limited. All rights reserved.</div>
        <div style="display: flex; align-items: center; gap: 20px; flex-wrap: wrap;">
          <a href="privacy-policy/" style="color: #a1b5b0;">Privacy Policy</a>
          <a href="terms-and-conditions/" style="color: #a1b5b0;">Terms &amp; Conditions</a>
          <button type="button" id="back-to-top" class="back-to-top-btn" aria-label="Back to top of page">↑ Back to Top</button>
        </div>
      </div>'''
if old_fb in html:
    html = html.replace(old_fb, new_fb)
    print("Added Back to Top button in footer!")

# 9. Add scripts for FAQ Search Filter and Back to Top before </body>
enhancement_scripts = '''
  <script>
    // FAQ Instant Search Filter
    (function() {
      var searchInput = document.getElementById('faq-search');
      var clearBtn = document.getElementById('faq-clear');
      var faqItems = document.querySelectorAll('.faq details');

      if (searchInput && faqItems.length) {
        searchInput.addEventListener('input', function() {
          var q = searchInput.value.toLowerCase().trim();
          clearBtn.style.display = q ? 'inline-block' : 'none';

          faqItems.forEach(function(item) {
            var text = item.textContent.toLowerCase();
            if (!q || text.indexOf(q) !== -1) {
              item.style.display = '';
              if (q) item.open = true;
            } else {
              item.style.display = 'none';
            }
          });
        });

        clearBtn.addEventListener('click', function() {
          searchInput.value = '';
          clearBtn.style.display = 'none';
          faqItems.forEach(function(item) {
            item.style.display = '';
          });
          searchInput.focus();
        });
      }

      // Back to Top Smooth Scroll
      var backBtn = document.getElementById('back-to-top');
      if (backBtn) {
        backBtn.addEventListener('click', function() {
          window.scrollTo({ top: 0, behavior: 'smooth' });
        });
      }
    })();
  </script>
'''

html = html.replace('</body>', enhancement_scripts + '\n</body>')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Redesign HTML changes successfully applied to index.html!")
