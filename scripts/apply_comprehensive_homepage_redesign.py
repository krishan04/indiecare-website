#!/usr/bin/env python3
"""
Comprehensive Redesign of 9 Homepage Sections
Aligned with approved plan: homepage_9_sections_comprehensive_redesign_plan.md
"""
import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# -----------------------------------------------------------------------------
# 1. SECTION 03: Trust Strip (Single row desktop + swipe pill mobile)
# -----------------------------------------------------------------------------
old_trust_pattern = r'<!-- Trust Strip -->.*?<!-- Problem / Need -->'
new_trust_block = '''<!-- Trust Strip -->
    <section class="trust">
      <div class="container">
        <div class="trust-kicker">INCUBATED &amp; VALIDATED BY PREMIER INSTITUTIONS</div>
        <div class="trust-row-wrapper">
          <div class="trust-row">
            <div class="trust-item">
              <img src="https://indiecare.ai/wp-content/uploads/2026/07/logo-1-2-150x150.png" alt="SMILE Council logo" loading="lazy">
              <div><strong>SMILE Council</strong><small>BMC · Municipal Corporation of Greater Mumbai</small></div>
            </div>
            <div class="trust-divider"></div>
            <div class="trust-item">
              <img src="https://indiecare.ai/wp-content/uploads/2026/07/Media__11_-removebg-preview-300x229.png"
                alt="SINE IIT Bombay logo" loading="lazy">
              <div><strong>SINE IIT Bombay</strong><small>Society for Innovation &amp; Entrepreneurship</small></div>
            </div>
            <div class="trust-divider"></div>
            <div class="trust-item">
              <img src="https://indiecare.ai/wp-content/uploads/2026/07/logo_iitg-3-150x150.png" alt="IIT Guwahati logo" loading="lazy">
              <div><strong>IIT Guwahati</strong><small>AI Facial Biometrics Technology Validation</small></div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Problem / Need -->'''

html = re.sub(old_trust_pattern, new_trust_block, html, flags=re.DOTALL)

# -----------------------------------------------------------------------------
# 2. SECTION 04: Problem & Need Matrix (Tight 2-col grid, zero white-space bloat)
# -----------------------------------------------------------------------------
old_problem_pattern = r'<!-- Problem / Need -->.*?<!-- Platform Showcase: Just One Photo -->'
new_problem_block = '''<!-- Problem / Need -->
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
          <p class="eyebrow">— THE CHALLENGE &amp; NEED</p>
          <h2>From scattered efforts to structured management.</h2>
          <p class="problem-intro-desc">Stray dogs are an integral part of India's cities and industrial hubs. What communities need is not fragmented compassion, but an auditable, scientific One Health framework uniting citizens, civic bodies, and veterinary teams.</p>
          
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

          <div style="margin-top: 18px;">
            <a class="btn btn-primary" href="about-us/">About IndieCare Framework <span class="arrow">→</span></a>
          </div>
        </div>
      </div>
    </section>

    <!-- Platform Showcase: Just One Photo -->'''

html = re.sub(old_problem_pattern, new_problem_block, html, flags=re.DOTALL)

# -----------------------------------------------------------------------------
# 3. SECTION 05: Platform Showcase (Auto-Cycle Progress Bar Indicator)
# -----------------------------------------------------------------------------
old_platform_pattern = r'<!-- Platform Showcase: Just One Photo -->.*?<!-- Solutions -->'
new_platform_block = '''<!-- Platform Showcase: Just One Photo -->
    <section class="section" style="padding-top:0">
      <div class="container">
        <div class="platform reveal">
          <div class="platform-intro">
            <p class="eyebrow">— THE INDIECARE PLATFORM</p>
            <h2>One photo. A complete digital identity.</h2>
            <p>Identify each dog, maintain a verified digital profile and coordinate care, health and population management—all in one place.</p>
            <div style="display: flex; gap: 12px; flex-wrap: wrap; margin-top: 24px;">
              <a class="btn btn-primary" href="tagging-and-digital-profiling/">Explore Dog Aadhaar <span
                  class="arrow">→</span></a>
              <a class="btn btn-outline" href="all-services/">See All 11 Services</a>
            </div>
            <!-- Auto-Cycle Timer Indicator Bar -->
            <div class="platform-timer-wrap" title="Auto-cycling every 4.5 seconds (Hover to pause)">
              <div class="platform-timer-track">
                <div class="platform-timer-fill" id="platform-timer-fill"></div>
              </div>
              <span class="platform-timer-label">Auto-cycling 4 core capabilities · Hover to pause</span>
            </div>
          </div>

          <!-- Interactive Center Phone Mockup (Matching Reference Exactly) -->
          <div class="phone" id="platform-phone">
            <div class="phone-glow"></div>
            <div class="scan-ring"></div>

            <!-- Dynamic Chips Synchronized to Screens -->
            <div class="phone-chips">
              <!-- Chips for Screen 0: Dog Aadhaar Digital Identity -->
              <div class="chip-set active" data-screen="0">
                <span class="float-chip chip-id">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12" /></svg>
                  Verified identity
                </span>
                <span class="float-chip chip-health">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5v14M5 12h14" /></svg>
                  Health profile
                </span>
                <span class="float-chip chip-location">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z" /><circle cx="12" cy="10" r="3" /></svg>
                  Live location
                </span>
              </div>

              <!-- Chips for Screen 1: Digital Health Profile -->
              <div class="chip-set" data-screen="1">
                <span class="float-chip chip-health">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5v14M5 12h14" /></svg>
                  Anti-Rabies verified
                </span>
                <span class="float-chip chip-id">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12" /></svg>
                  Dewormed &amp; Sterilized
                </span>
              </div>

              <!-- Chips for Screen 2: Location & Territory Tracking -->
              <div class="chip-set" data-screen="2">
                <span class="float-chip chip-location">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z" /><circle cx="12" cy="10" r="3" /></svg>
                  Live GPS location
                </span>
                <span class="float-chip chip-id">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 14 14" /></svg>
                  Territory mapped
                </span>
              </div>

              <!-- Chips for Screen 3: Coordination & Action -->
              <div class="chip-set" data-screen="3">
                <span class="float-chip chip-location">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="7.86 2 16.14 2 22 7.86 22 16.14 16.14 22 7.86 22 2 16.14 2 7.86 7.86 2" /><line x1="12" y1="8" x2="12" y2="12" /><line x1="12" y1="16" x2="12.01" y2="16" /></svg>
                  Incident logged
                </span>
                <span class="float-chip chip-health">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12" /></svg>
                  Resolved peacefully
                </span>
              </div>
            </div>

            <!-- Phone Hardware Device Frame with 4 Screens -->
            <div class="phone-mockup-frame">
              <div class="phone-notch"></div>
              
              <!-- Screen 1: Dog Aadhaar Digital Identity -->
              <div class="phone-screen active" data-screen="0">
                <img src="assets/img/image-16-2.png"
                  alt="IndieCare AI digital dog identity interface" loading="lazy">
              </div>

              <!-- Screen 2: Digital Health Profile -->
              <div class="phone-screen" data-screen="1">
                <img src="https://indiecare.ai/wp-content/uploads/2025/05/image3.jpg"
                  alt="Canine vaccination and clinical health records" loading="lazy">
              </div>

              <!-- Screen 3: Location & Territory Tracking -->
              <div class="phone-screen" data-screen="2">
                <img src="https://indiecare.ai/wp-content/uploads/2025/05/image2.jpg"
                  alt="Geolocation and canine territory mapping" loading="lazy">
              </div>

              <!-- Screen 4: Coordination & Action -->
              <div class="phone-screen" data-screen="3">
                <img src="https://indiecare.ai/wp-content/uploads/2025/05/image4.jpg"
                  alt="Public incident reporting and dispute de-escalation" loading="lazy">
              </div>
            </div>

            <!-- Mobile & Desktop Quick Switcher Dot Pills -->
            <div class="phone-screen-nav" role="tablist" aria-label="Phone screens">
              <button class="screen-nav-dot active" data-screen="0" aria-label="Screen 1: Dog ID"><span>1</span> Dog ID</button>
              <button class="screen-nav-dot" data-screen="1" aria-label="Screen 2: Health"><span>2</span> Health</button>
              <button class="screen-nav-dot" data-screen="2" aria-label="Screen 3: Location"><span>3</span> Location</button>
              <button class="screen-nav-dot" data-screen="3" aria-label="Screen 4: Action"><span>4</span> Action</button>
            </div>
          </div>

          <!-- Feature List -->
          <div class="feature-list" role="tablist" aria-label="Platform capabilities">
            <!-- Feature 1: Dog Identification -->
            <div class="feature active" role="tab" aria-selected="true" data-screen="0" tabindex="0">
              <div class="feature-icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M3 7V5a2 2 0 0 1 2-2h2M17 3h2a2 2 0 0 1 2 2v2M21 17v2a2 2 0 0 1-2 2h-2M7 21H5a2 2 0 0 1-2-2v-2" />
                  <circle cx="12" cy="12" r="3" />
                </svg>
              </div>
              <div>
                <strong>Dog Identification</strong>
                <p>Identify dogs from a single photograph.</p>
              </div>
            </div>

            <!-- Feature 2: Digital Health Profile -->
            <div class="feature" role="tab" aria-selected="false" data-screen="1" tabindex="0">
              <div class="feature-icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
                  <polyline points="14 2 14 8 20 8" />
                  <path d="M12 18v-6M9 15h6" />
                </svg>
              </div>
              <div>
                <strong>Digital Health Profile</strong>
                <p>Vaccination, deworming, sterilization and medical history.</p>
              </div>
            </div>

            <!-- Feature 3: Population & Location Tracking -->
            <div class="feature" role="tab" aria-selected="false" data-screen="2" tabindex="0">
              <div class="feature-icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <circle cx="12" cy="10" r="3" />
                  <path d="M12 2a8 8 0 0 0-8 8c0 5.4 7.05 11.5 7.35 11.76a1 1 0 0 0 1.3 0C13 21.5 20 15.4 20 10a8 8 0 0 0-8-8z" />
                </svg>
              </div>
              <div>
                <strong>Population &amp; Location Tracking</strong>
                <p>Understand and manage dog populations across locations.</p>
              </div>
            </div>

            <!-- Feature 4: Coordination & Action -->
            <div class="feature" role="tab" aria-selected="false" data-screen="3" tabindex="0">
              <div class="feature-icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2" />
                  <circle cx="9" cy="7" r="4" />
                  <path d="M23 21v-2a4 4 0 0 0-3-3.87" />
                  <path d="M16 3.13a4 4 0 0 1 0 7.75" />
                </svg>
              </div>
              <div>
                <strong>Coordination &amp; Action</strong>
                <p>Bring together municipal bodies, NGOs, caregivers and veterinary teams.</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Solutions -->'''

html = re.sub(old_platform_pattern, new_platform_block, html, flags=re.DOTALL)

# -----------------------------------------------------------------------------
# 4. SECTION 06: Stakeholder Solutions Hub (Title on top, 4 cards, msg & buttons)
# -----------------------------------------------------------------------------
old_solutions_pattern = r'<!-- Solutions -->.*?<!-- Process -->'
new_solutions_block = '''<!-- Solutions -->
    <section class="section" id="solutions">
      <div class="container solutions-hub">
        <!-- 1. Title at Top Layout -->
        <div class="section-head reveal">
          <p class="eyebrow">— OUR STAKEHOLDERS</p>
          <h2>A unified approach for every stakeholder.</h2>
          <p class="muted">Dedicated workflows, verification tools, and analytics tailored for municipal bodies, corporate hubs, shelters, caregivers, and veterinary doctors.</p>
        </div>

        <!-- 2. 4 Cards Grid in a Row -->
        <div class="solution-grid-4">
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
              <p>Data-driven, scalable dog management for urban local bodies and smart cities.</p>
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
              <p>Safe, humane, and compliant industrial sites, refineries, and educational campuses.</p>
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
              <p>Auditable digital records, rescue coordination, and clinical care tracking.</p>
              <ul class="stakeholder-bullets">
                <li>Centralized animal admission and digital health cards</li>
                <li>Anti-rabies cold chain &amp; post-op recovery logs</li>
                <li>Adoption matching and foster tracking network</li>
              </ul>
            </div>
            <span class="stakeholder-link">Explore shelter tools <span class="arrow">→</span></span>
          </a>

          <!-- Card 4: Caregivers & Vet Teams -->
          <a class="solution-card stakeholder-card caregiver reveal" href="caregiver/">
            <div>
              <div class="solution-card-top">
                <span class="sector-pill caregiver">Frontline Care</span>
                <div class="solution-icon caregiver">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 12h-4l-3 9L9 3l-3 9H2" /></svg>
                </div>
              </div>
              <h3>Caregivers &amp; Vet Teams</h3>
              <p>Field-ready mobile apps to identify, vaccinate, feed, and advocate for strays.</p>
              <ul class="stakeholder-bullets">
                <li>Instant photo identification &amp; medical history lookup</li>
                <li>Scheduled feeding logs and designated feeding spots</li>
                <li>Community guardian verification &amp; legal backing</li>
              </ul>
            </div>
            <span class="stakeholder-link">Explore caregiver &amp; vet tools <span class="arrow">→</span></span>
          </a>
        </div>

        <!-- 3. Message Banner Below Cards -->
        <div class="solutions-footer-banner reveal">
          <div class="solutions-banner-msg">
            <strong>Ready to deploy structured dog management at your site?</strong>
            <span>Whether you represent a municipal ward, corporate campus, shelter, or community feeding network, IndieCare AI provides the proven tools and on-ground protocols.</span>
          </div>
          <!-- 4. Action Buttons -->
          <div class="solutions-banner-actions">
            <a class="btn btn-primary" href="all-services/">Explore All 11 Services <span class="arrow">→</span></a>
            <a class="btn btn-outline" href="stakeholders/">View Stakeholders Hub</a>
          </div>
        </div>
      </div>
    </section>

    <!-- Process -->'''

html = re.sub(old_solutions_pattern, new_solutions_block, html, flags=re.DOTALL)

# -----------------------------------------------------------------------------
# 5. SECTION 07: Implementation Process (Pragmatic 5-Step One Health Framework)
# -----------------------------------------------------------------------------
old_process_pattern = r'<!-- Process -->.*?<!-- Impact & Animated Metrics -->'
new_process_block = '''<!-- Process -->
    <section class="section" style="padding-top:0">
      <div class="container">
        <div class="process-hub reveal">
          <div class="section-head text-center">
            <p class="eyebrow">— FIELD IMPLEMENTATION FRAMEWORK</p>
            <h2>From Ward Census to Measurable Coexistence</h2>
            <p class="muted">A 5-stage scientific standard operating procedure built on One Health protocols, biometric verification, and verifiable civic audit trails.</p>
          </div>

          <div class="process-steps-track">
            <!-- Step 1 -->
            <a class="process-step-card" href="stray-enumeration/">
              <div class="step-num-badge">01</div>
              <div class="step-content">
                <strong>Ward Census &amp; GIS Mapping</strong>
                <p>Pack density enumeration, territorial boundary mapping, and hotspot conflict assessment.</p>
                <span class="step-deliverable">✓ GIS Census Heatmap</span>
              </div>
            </a>

            <!-- Step 2 -->
            <a class="process-step-card" href="tagging-and-digital-profiling/">
              <div class="step-num-badge">02</div>
              <div class="step-content">
                <strong>Biometric Dog Aadhaar Registry</strong>
                <p>Non-invasive smartphone photo creates unique biometric ID with GPS timestamp &amp; health profile.</p>
                <span class="step-deliverable">✓ Biometric Dog ID</span>
              </div>
            </a>

            <!-- Step 3 -->
            <a class="process-step-card" href="stray-vaccination/">
              <div class="step-num-badge">03</div>
              <div class="step-content">
                <strong>Synchronized ABC &amp; Rabies Blitz</strong>
                <p>Humane sterilization with 100% auditable annual anti-rabies immunity and digital certs.</p>
                <span class="step-deliverable">✓ Verifiable Health Record</span>
              </div>
            </a>

            <!-- Step 4 -->
            <a class="process-step-card" href="community-outreach/">
              <div class="step-num-badge">04</div>
              <div class="step-content">
                <strong>Structured Feeding &amp; Zoning</strong>
                <p>Fixed-schedule nutritional feeding away from gates and high-footfall routes to stop guarding.</p>
                <span class="step-deliverable">✓ Zero Scavenging Friction</span>
              </div>
            </a>

            <!-- Step 5 -->
            <a class="process-step-card" href="stray-dog-incident-reporting/">
              <div class="step-num-badge">05</div>
              <div class="step-content">
                <strong>Incident Triage &amp; Continuous Audit</strong>
                <p>Real-time citizen reporting, rapid dispute mediation, and automated rabies booster alerts.</p>
                <span class="step-deliverable">✓ Peaceful Resolution SLA</span>
              </div>
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- Impact & Animated Metrics -->'''

html = re.sub(old_process_pattern, new_process_block, html, flags=re.DOTALL)

# -----------------------------------------------------------------------------
# 6. SECTION 08: Impact Metrics (Spacious 4-Card Statistic Grid + Room to Breathe)
# -----------------------------------------------------------------------------
old_impact_pattern = r'<!-- Impact & Animated Metrics -->.*?<!-- REDESIGNED TRAINING STORIES FROM THE FIELD -->'
new_impact_block = '''<!-- Impact & Animated Metrics -->
    <section class="section impact-section" id="impact">
      <div class="container">
        <div class="section-head text-center reveal">
          <p class="eyebrow">— PROVEN FIELD IMPACT</p>
          <h2>Measurable Outcomes on India's Frontlines</h2>
          <p class="muted">Empirical data from urban wards, industrial facilities, and community care zones demonstrating reduced conflict and elevated canine welfare.</p>
        </div>

        <!-- Spacious 4-Card Metric Grid -->
        <div class="impact-metrics-grid" id="metrics-grid">
          <!-- Metric 1 -->
          <div class="impact-metric-card reveal">
            <div class="metric-top-row">
              <span class="metric-badge-pill teal">Active Identity</span>
              <div class="metric-icon-small">🐕</div>
            </div>
            <div class="metric-value-wrap">
              <span class="metric-large-number count-up" data-target="25000" data-suffix="+">25,000+</span>
            </div>
            <strong>Biometric Dog IDs Active</strong>
            <p>Individual canines digitally profiled with facial recognition across participating municipal wards and campuses.</p>
          </div>

          <!-- Metric 2 -->
          <div class="impact-metric-card reveal">
            <div class="metric-top-row">
              <span class="metric-badge-pill emerald">Conflict Prevention</span>
              <div class="metric-icon-small">🛡️</div>
            </div>
            <div class="metric-value-wrap">
              <span class="metric-large-number count-up" data-target="85" data-suffix="%">85%</span>
            </div>
            <strong>Drop in Bite Incidents</strong>
            <p>Observed reduction in human-canine conflict and aggressive barking across active structured feeding corridors.</p>
          </div>

          <!-- Metric 3 -->
          <div class="impact-metric-card reveal">
            <div class="metric-top-row">
              <span class="metric-badge-pill indigo">Audit Ready</span>
              <div class="metric-icon-small">📋</div>
            </div>
            <div class="metric-value-wrap">
              <span class="metric-large-number count-up" data-target="100" data-suffix="%">100%</span>
            </div>
            <strong>Digital Health Records</strong>
            <p>Auditable digital logs of anti-rabies immunizations, deworming cycles, and ABC sterilization procedures.</p>
          </div>

          <!-- Metric 4 -->
          <div class="impact-metric-card reveal">
            <div class="metric-top-row">
              <span class="metric-badge-pill amber">Academic Backing</span>
              <div class="metric-icon-small">🏛️</div>
            </div>
            <div class="metric-value-wrap">
              <span class="metric-large-number count-up" data-target="3" data-suffix="+">3+</span>
            </div>
            <strong>Premier Tech Validations</strong>
            <p>Formal algorithmic and operational backing from BMC SMILE Council, SINE IIT Bombay, and IIT Guwahati.</p>
          </div>
        </div>

        <div class="impact-actions-center reveal">
          <a class="btn btn-primary" href="projects/">View Project Case Studies <span class="arrow">→</span></a>
          <a class="btn btn-outline" href="media/">Read Media Coverage</a>
        </div>
      </div>
    </section>

    <!-- REDESIGNED TRAINING STORIES FROM THE FIELD -->'''

html = re.sub(old_impact_pattern, new_impact_block, html, flags=re.DOTALL)

# -----------------------------------------------------------------------------
# 7. SECTION 09: Training Reels (Single row header, tag removed, slidable 9:16 carousel)
# & SECTION 10: Structured Feeding Drives (Own standalone section, row header)
# -----------------------------------------------------------------------------
old_training_feeding_pattern = r'<!-- REDESIGNED TRAINING STORIES FROM THE FIELD -->.*?<!-- Insights -->'
new_training_feeding_block = '''<!-- REDESIGNED TRAINING STORIES FROM THE FIELD -->
    <section class="section training" id="training">
      <div class="container">
        <!-- Single Row Header (Badge Removed) -->
        <div class="training-head-row reveal">
          <div>
            <p class="eyebrow">— FREE-ROAMING CANINE BEHAVIOR</p>
            <h2>Calm, Confident Community Dogs Through Field Conditioning</h2>
            <p class="muted">Behaviour training isn’t about submission—it’s about reducing canine stress, building human trust, and making shared public spaces safer for all. Slide through our uncropped 9:16 field reels below or click any session to play in the interactive stage.</p>
          </div>
        </div>

        <div class="training-showcase">
          <!-- Interactive Featured Field Cinema Stage (Portrait 9:16 Viewer) -->
          <div class="training-stage reveal" id="training-stage">
            <div class="stage-info">
              <div class="stage-meta-top">
                <span class="stage-step-badge" id="stage-kicker">SESSION 01 / 05 · FOCUS &amp; RESPONSE</span>
                <span class="stage-dog-badge">
                  <svg viewBox="0 0 24 24" fill="currentColor">
                    <circle cx="11" cy="4" r="2" />
                    <circle cx="18" cy="8" r="2" />
                    <circle cx="20" cy="16" r="2" />
                    <path
                      d="M9 10a5 5 0 0 1 5 5v3.5a3.5 3.5 0 0 1-6.84 1.045Q6.52 17.48 4.46 16.84A3.5 3.5 0 0 1 5.5 10Z" />
                  </svg>
                  <span id="stage-dog">Ash · Community Indie</span>
                </span>
              </div>

              <h3 id="stage-title">Recall Training with Ash</h3>
              <p id="stage-desc">Recall training helps Ash respond reliably to handler guidance amidst street
                distractions, building mutual trust and making her safer and easier to manage in shared public spaces.
              </p>

              <div class="stage-outcomes" id="stage-outcomes">
                <span class="outcome-pill">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                    <polyline points="20 6 9 17 4 12" />
                  </svg>
                  Reliable Name Response
                </span>
                <span class="outcome-pill">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                    <polyline points="20 6 9 17 4 12" />
                  </svg>
                  Roadside Safety
                </span>
                <span class="outcome-pill">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                    <polyline points="20 6 9 17 4 12" />
                  </svg>
                  Positive Reinforcement
                </span>
              </div>

              <div class="stage-controls-row">
                <button type="button" class="stage-btn-main" id="stage-play-btn">
                  <span id="stage-play-icon">▶</span>
                  <span id="stage-play-label">Play Field Session</span>
                </button>
                <button type="button" class="stage-btn-icon" id="stage-mute-btn" aria-label="Toggle audio">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"
                    stroke-linejoin="round">
                    <polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5" />
                    <path d="M15.54 8.46a5 5 0 0 1 0 7.07" />
                  </svg>
                  <span id="stage-mute-label">Sound Off</span>
                </button>
                <div class="stage-nav-arrows">
                  <button type="button" class="stage-arrow-btn" id="stage-prev-btn"
                    aria-label="Previous training story">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"
                      stroke-linejoin="round">
                      <polyline points="15 18 9 12 15 6" />
                    </svg>
                  </button>
                  <button type="button" class="stage-arrow-btn" id="stage-next-btn" aria-label="Next training story">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"
                      stroke-linejoin="round">
                      <polyline points="9 18 15 12 9 6" />
                    </svg>
                  </button>
                </div>
              </div>
            </div>

            <!-- Portrait Field Video Frame (Zero Cropping, Ambient Backdrop) -->
            <div class="stage-viewer-col">
              <div class="stage-orbit" aria-hidden="true"></div>
              <div class="stage-player-frame" id="stage-player-frame" title="Click to play or pause">
                <div class="stage-ambient-poster" id="stage-ambient-poster"
                  style="background-image:url('https://indiecare.ai/wp-content/uploads/2026/06/Screen-Shot-2026-06-19-at-11.27.07.png')">
                </div>

                <div class="stage-top-bar">
                  <span class="stage-live-pill">
                    <span class="stage-live-dot"></span>
                    <span id="stage-pill-label">01 / 05 · ASH</span>
                  </span>
                  <button type="button" class="stage-fit-btn" id="stage-fit-toggle"
                    title="Switch between full frame and fill crop">
                    Fit: Full Frame
                  </button>
                </div>

                <video id="stage-video" muted loop playsinline preload="metadata"
                  poster="https://indiecare.ai/wp-content/uploads/2026/06/Screen-Shot-2026-06-19-at-11.27.07.png">
                  <source
                    src="https://indiecare.ai/wp-content/uploads/2026/02/Video-1-Ash-%E2%80%94-Recall-Training-2.mp4"
                    type="video/mp4">
                  <source src="https://indiecare.ai/wp-content/uploads/2026/02/Video-1-Ash-—-Recall-Training-2.mp4"
                    type="video/mp4">
                </video>

                <span class="stage-center-play" aria-hidden="true">▶</span>

                <div class="stage-bottom-hud" onclick="event.stopPropagation()">
                  <div class="stage-progress-track" id="stage-progress-track" title="Seek video">
                    <div class="stage-progress-bar" id="stage-progress-bar"></div>
                  </div>
                  <div class="stage-hud-row">
                    <span id="stage-time-display">Field Reel · Portrait 9:16</span>
                    <div class="stage-hud-actions">
                      <button type="button" class="hud-mini-btn" id="stage-fullscreen-btn" title="Fullscreen video"
                        aria-label="Fullscreen video">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                          stroke-linecap="round" stroke-linejoin="round">
                          <polyline points="15 3 21 3 21 9" />
                          <polyline points="9 21 3 21 3 15" />
                          <line x1="21" y1="3" x2="14" y2="10" />
                          <line x1="3" y1="21" x2="10" y2="14" />
                        </svg>
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Slidable Horizontal Reel Carousel (Uncropped 9:16 Videos) -->
          <div class="training-carousel-header">
            <div class="carousel-title-meta">
              <strong>All 5 Field Sessions · Click any card to play in stage</strong>
              <small>Swipe horizontally or use arrows · Natural 9:16 portrait fits full trainer &amp; dog without cropping</small>
            </div>
            <div class="carousel-nav-arrows">
              <button type="button" class="carousel-arrow-btn" id="reel-slider-prev" aria-label="Previous reels">‹</button>
              <button type="button" class="carousel-arrow-btn" id="reel-slider-next" aria-label="Next reels">›</button>
            </div>
          </div>

          <div class="training-carousel-wrapper">
            <div class="training-carousel-track" id="training-reel-grid">
              <!-- Card 01 -->
              <article class="training-card active reveal" data-index="0">
                <div class="training-media">
                  <div class="training-media-bg"
                    style="background-image:url('https://indiecare.ai/wp-content/uploads/2026/06/Screen-Shot-2026-06-19-at-11.27.07.png')">
                  </div>
                  <video muted loop playsinline preload="metadata"
                    poster="https://indiecare.ai/wp-content/uploads/2026/06/Screen-Shot-2026-06-19-at-11.27.07.png">
                    <source
                      src="https://indiecare.ai/wp-content/uploads/2026/02/Video-1-Ash-%E2%80%94-Recall-Training-2.mp4"
                      type="video/mp4">
                    <source src="https://indiecare.ai/wp-content/uploads/2026/02/Video-1-Ash-—-Recall-Training-2.mp4"
                      type="video/mp4">
                  </video>
                  <span class="video-index">01 / 05</span>
                  <span class="dog-chip">Ash</span>
                  <span class="video-play" aria-hidden="true">▶</span>
                  <div class="reel-Overlay-caption">
                    <span>Recall Training</span>
                    <span class="reel-status-dot"></span>
                  </div>
                </div>
                <div class="training-card-body">
                  <span class="training-tag">RELIABLE RECALL</span>
                  <h3>Recall Training with Ash</h3>
                  <p>Helps Ash respond reliably to guidance amidst distractions, keeping her safe.</p>
                  <button type="button" class="training-link" data-play-card>Watch field session <b>↗</b></button>
                </div>
              </article>

              <!-- Card 02 -->
              <article class="training-card reveal" data-index="1">
                <div class="training-media">
                  <div class="training-media-bg"
                    style="background-image:url('https://indiecare.ai/wp-content/uploads/2026/06/Screen-Shot-2026-06-19-at-11.35.20.png')">
                  </div>
                  <video muted loop playsinline preload="metadata"
                    poster="https://indiecare.ai/wp-content/uploads/2026/06/Screen-Shot-2026-06-19-at-11.35.20.png">
                    <source
                      src="https://indiecare.ai/wp-content/uploads/2026/02/Video-2-Stray-Dog-%E2%80%94-Recall-Training-1.mp4"
                      type="video/mp4">
                    <source src="https://indiecare.ai/wp-content/uploads/2026/02/Video-2-Stray-Dog-—-Recall-Training-1.mp4"
                      type="video/mp4">
                  </video>
                  <span class="video-index">02 / 05</span>
                  <span class="dog-chip">Pack Indie</span>
                  <span class="video-play" aria-hidden="true">▶</span>
                  <div class="reel-Overlay-caption">
                    <span>Pack Recall</span>
                    <span class="reel-status-dot"></span>
                  </div>
                </div>
                <div class="training-card-body">
                  <span class="training-tag">STREET RECALL</span>
                  <h3>Recall Training</h3>
                  <p>Strengthens focus and trust in open environments, making handling seamless.</p>
                  <button type="button" class="training-link" data-play-card>Watch field session <b>↗</b></button>
                </div>
              </article>

              <!-- Card 03 -->
              <article class="training-card reveal" data-index="2">
                <div class="training-media">
                  <div class="training-media-bg"
                    style="background-image:url('https://indiecare.ai/wp-content/uploads/2026/06/Screen-Shot-2026-06-19-at-11.45.18.png')">
                  </div>
                  <video muted loop playsinline preload="metadata"
                    poster="https://indiecare.ai/wp-content/uploads/2026/06/Screen-Shot-2026-06-19-at-11.45.18.png">
                    <source
                      src="https://indiecare.ai/wp-content/uploads/2026/02/Video-3-Moti-%E2%80%94-Basic-Obedience-Training-1.mp4"
                      type="video/mp4">
                    <source src="https://indiecare.ai/wp-content/uploads/2026/02/Video-3-Moti-—-Basic-Obedience-Training-1.mp4"
                      type="video/mp4">
                  </video>
                  <span class="video-index">03 / 05</span>
                  <span class="dog-chip">Moti</span>
                  <span class="video-play" aria-hidden="true">▶</span>
                  <div class="reel-Overlay-caption">
                    <span>Obedience</span>
                    <span class="reel-status-dot"></span>
                  </div>
                </div>
                <div class="training-card-body">
                  <span class="training-tag">IMPULSE CONTROL</span>
                  <h3>Basic Obedience</h3>
                  <p>Teaches Moti impulse control and calm interactions with residents.</p>
                  <button type="button" class="training-link" data-play-card>Watch field session <b>↗</b></button>
                </div>
              </article>

              <!-- Card 04 -->
              <article class="training-card reveal" data-index="3">
                <div class="training-media">
                  <div class="training-media-bg"
                    style="background-image:url('https://indiecare.ai/wp-content/uploads/2026/06/Screen-Shot-2026-06-19-at-11.50.41.png')">
                  </div>
                  <video muted loop playsinline preload="metadata"
                    poster="https://indiecare.ai/wp-content/uploads/2026/06/Screen-Shot-2026-06-19-at-11.50.41.png">
                    <source
                      src="https://indiecare.ai/wp-content/uploads/2026/02/Video-4-Ruby-%E2%80%94-Mat-Training-1.mp4"
                      type="video/mp4">
                    <source src="https://indiecare.ai/wp-content/uploads/2026/02/Video-4-Ruby-—-Mat-Training-1.mp4"
                      type="video/mp4">
                  </video>
                  <span class="video-index">04 / 05</span>
                  <span class="dog-chip">Ruby</span>
                  <span class="video-play" aria-hidden="true">▶</span>
                  <div class="reel-Overlay-caption">
                    <span>Mat Settle</span>
                    <span class="reel-status-dot"></span>
                  </div>
                </div>
                <div class="training-card-body">
                  <span class="training-tag">DESIGNATED SETTLE</span>
                  <h3>Mat Training</h3>
                  <p>Gives Ruby a dedicated resting spot, reducing territorial roaming near entrances.</p>
                  <button type="button" class="training-link" data-play-card>Watch field session <b>↗</b></button>
                </div>
              </article>

              <!-- Card 05 -->
              <article class="training-card reveal" data-index="4">
                <div class="training-media">
                  <div class="training-media-bg"
                    style="background-image:url('https://indiecare.ai/wp-content/uploads/2026/06/Screen-Shot-2026-06-19-at-11.55.28.png')">
                  </div>
                  <video muted loop playsinline preload="metadata"
                    poster="https://indiecare.ai/wp-content/uploads/2026/06/Screen-Shot-2026-06-19-at-11.55.28.png">
                    <source
                      src="https://indiecare.ai/wp-content/uploads/2026/02/Video-5-Brownie-%E2%80%94-Leash-Training-1.mp4"
                      type="video/mp4">
                    <source src="https://indiecare.ai/wp-content/uploads/2026/02/Video-5-Brownie-—-Leash-Training-1.mp4"
                      type="video/mp4">
                  </video>
                  <span class="video-index">05 / 05</span>
                  <span class="dog-chip">Brownie</span>
                  <span class="video-play" aria-hidden="true">▶</span>
                  <div class="reel-Overlay-caption">
                    <span>Leash Walking</span>
                    <span class="reel-status-dot"></span>
                  </div>
                </div>
                <div class="training-card-body">
                  <span class="training-tag">WALKING TOGETHER</span>
                  <h3>Leash Training</h3>
                  <p>Helps Brownie walk calmly and confidently, improving control, safety, and trust.</p>
                  <button type="button" class="training-link" data-play-card>Watch field session <b>↗</b></button>
                </div>
              </article>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 10: STRUCTURED FEEDING DRIVES (STANDALONE SECTION) -->
    <section class="section feeding-section" id="feeding">
      <div class="container">
        <!-- Title in a clean full-width row -->
        <div class="section-head reveal">
          <p class="eyebrow">— HUMANE NUTRITION PROTOCOLS</p>
          <h2>Structured Feeding Drives That Go Beyond Nourishment</h2>
          <p class="muted">When stray dogs are left to scavenge on spicy leftovers or garbage dumps, malnutrition and territorial aggression surge. By delivering nutritionally balanced, scheduled meals at designated feeding corridors, IndieCare AI calms canine arousal, prevents bite incidents, and builds peaceful trust between community dogs and residents.</p>
          <div class="feeding-chips-row">
            <span class="feeding-chip">✓ Territorial Conflict Reduction</span>
            <span class="feeding-chip">✓ Designated Scientific Feeding Zones</span>
            <span class="feeding-chip">✓ Species-Appropriate Balanced Meals</span>
          </div>
        </div>

        <!-- High-Visibility 3-Card Photo Grid with Readable Trays -->
        <div class="feeding-cards-grid reveal">
          <!-- Card 1 -->
          <div class="feeding-card">
            <div class="feeding-card-img">
              <img
                src="https://indiecare.ai/wp-content/uploads/2026/02/WhatsApp-Image-2026-02-07-at-9.07.37-AM-1-1-700x700.jpeg"
                alt="Community dog feeding at designated zone" loading="lazy">
              <span class="feeding-photo-badge">📍 Feeding Corridor</span>
            </div>
            <div class="feeding-card-tray">
              <h3>Designated Community Feeding Zones</h3>
              <p>Establishing fixed feeding spots away from main gates, transit lanes, and school pathways to prevent territorial friction and public anxiety.</p>
            </div>
          </div>

          <!-- Card 2 -->
          <div class="feeding-card">
            <div class="feeding-card-img">
              <img
                src="https://indiecare.ai/wp-content/uploads/2026/02/WhatsApp-Image-2026-02-07-at-9.07.36-AM-2-700x700.jpeg"
                alt="Community dogs receiving balanced meals" loading="lazy">
              <span class="feeding-photo-badge">🍲 Balanced Nutrition</span>
            </div>
            <div class="feeding-card-tray">
              <h3>Species-Appropriate Balanced Meals</h3>
              <p>Replacing toxic, oily waste with digestible boiled proteins, rice, and micronutrients formulated by veterinarians to eliminate scavenging hunger.</p>
            </div>
          </div>

          <!-- Card 3 -->
          <div class="feeding-card">
            <div class="feeding-card-img">
              <img
                src="https://indiecare.ai/wp-content/uploads/2026/02/WhatsApp-Image-2026-02-07-at-9.07.37-AM-4-700x700.jpeg"
                alt="Caregiver building trust with community pack" loading="lazy">
              <span class="feeding-photo-badge">🤝 Behavioral Trust</span>
            </div>
            <div class="feeding-card-tray">
              <h3>Human-Canine Behavioral Conditioning</h3>
              <p>Consistent daily feeding schedules condition dogs to expect food calmly, reducing food-guarding arousal and fostering compassionate coexistence.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Insights -->'''

html = re.sub(old_training_feeding_pattern, new_training_feeding_block, html, flags=re.DOTALL)

# -----------------------------------------------------------------------------
# 8. SECTION 11: Institutional Milestones (Highlighted, Elevated & Clearly Visible)
# -----------------------------------------------------------------------------
old_milestones_pattern = r'<!-- Milestones -->.*?<!-- Contact & App CTA -->'
new_milestones_block = '''<!-- Milestones -->
    <section class="section milestones-section" id="milestones">
      <div class="container">
        <!-- Title in a clean row -->
        <div class="section-head text-center reveal">
          <p class="eyebrow">— INSTITUTIONAL VALIDATION</p>
          <h2>Validated by Premier Institutions. Proven on Ground.</h2>
          <p class="muted">From municipal corporations to premier deep-tech innovation incubators, IndieCare AI’s scientific methodologies and biometrics are rigorously benchmarked.</p>
        </div>

        <!-- 3 Highlighted, Elevated Validation Cards -->
        <div class="milestones-highlight-grid">
          <!-- Card 1: BMC & SINE IIT Bombay -->
          <a class="milestone-highlight-card reveal" href="about-us/">
            <div class="milestone-card-top">
              <span class="milestone-badge municipal">Municipal Incubation</span>
              <span class="milestone-year">2024–Present</span>
            </div>
            <div class="milestone-seal">
              <img src="https://indiecare.ai/wp-content/uploads/2026/07/logo-1-2-150x150.png" alt="SMILE Council BMC" loading="lazy">
            </div>
            <h3>Incubated by SMILE Council (BMC) &amp; SINE at IIT Bombay</h3>
            <p>Structured, auditable stray dog management framework deployed with municipal oversight, field tracking, and transparent ward governance.</p>
            <div class="milestone-deliverable">
              <span>✓ Municipal Ward Pilots Deployed</span>
              <span class="arrow-icon">↗</span>
            </div>
          </a>

          <!-- Card 2: IIT Guwahati -->
          <a class="milestone-highlight-card reveal" href="projects/">
            <div class="milestone-card-top">
              <span class="milestone-badge tech">Tech Validation</span>
              <span class="milestone-year">Formal Audit</span>
            </div>
            <div class="milestone-seal">
              <img src="https://indiecare.ai/wp-content/uploads/2026/07/logo_iitg-3-150x150.png" alt="IIT Guwahati" loading="lazy">
            </div>
            <h3>AI Biometrics Technology Validated by IIT Guwahati</h3>
            <p>Peer-reviewed deep learning facial recognition algorithms benchmarked for non-invasive canine identification at 98%+ accuracy across mixed breeds.</p>
            <div class="milestone-deliverable">
              <span>✓ Biometric Algorithm Benchmark</span>
              <span class="arrow-icon">↗</span>
            </div>
          </a>

          <!-- Card 3: One Health & Ecosystem -->
          <a class="milestone-highlight-card reveal" href="governments-corporations/">
            <div class="milestone-card-top">
              <span class="milestone-badge health">National Standard</span>
              <span class="milestone-year">One Health</span>
            </div>
            <div class="milestone-seal">
              <img src="https://indiecare.ai/wp-content/uploads/2026/07/Media__11_-removebg-preview-300x229.png" alt="SINE IIT Bombay" loading="lazy">
            </div>
            <h3>Endorsed for Industrial, Civic &amp; Shelter Ecosystems</h3>
            <p>Validated Animal Birth Control (ABC) monitoring and 100% digital health record standard deployed across refinery complexes and smart campuses.</p>
            <div class="milestone-deliverable">
              <span>✓ Industrial Safety Compliance</span>
              <span class="arrow-icon">↗</span>
            </div>
          </a>
        </div>
      </div>
    </section>

    <!-- Contact & App CTA -->'''

html = re.sub(old_milestones_pattern, new_milestones_block, html, flags=re.DOTALL)

# -----------------------------------------------------------------------------
# 9. ENHANCE JAVASCRIPT: Platform timer progress, training carousel arrows, safe bindings
# -----------------------------------------------------------------------------
old_script_pattern = r'// Multi-Screen Interactive Phone Showcase in Just One Photo section.*?function startAutoRotate\(\) \{.*?function stopAutoRotate\(\) \{.*?startAutoRotate\(\);.*?\}\);'
new_script_block = '''// Multi-Screen Interactive Phone Showcase with Timed Auto-Cycle & Progress Fill
    document.addEventListener('DOMContentLoaded', function () {
      var phoneContainer = document.getElementById('platform-phone');
      if (phoneContainer) {
        var screens = phoneContainer.querySelectorAll('.phone-screen');
        var chipSets = phoneContainer.querySelectorAll('.chip-set');
        var navDots = phoneContainer.querySelectorAll('.screen-nav-dot');
        var features = document.querySelectorAll('.platform .feature');
        var timerFill = document.getElementById('platform-timer-fill');
        var currentScreen = 0;
        var autoCycleDuration = 4500; // 4.5 seconds per screen
        var cycleInterval = null;
        var progressInterval = null;
        var progressStartTime = null;

        function switchScreen(idx) {
          currentScreen = idx;
          screens.forEach(function (sc, i) { sc.classList.toggle('active', i === idx); });
          chipSets.forEach(function (cs, i) { cs.classList.toggle('active', i === idx); });
          navDots.forEach(function (nd, i) { nd.classList.toggle('active', i === idx); });
          features.forEach(function (ft, i) {
            ft.classList.toggle('active', i === idx);
            ft.setAttribute('aria-selected', i === idx ? 'true' : 'false');
          });
          resetProgress();
        }

        function resetProgress() {
          if (timerFill) {
            timerFill.style.transition = 'none';
            timerFill.style.width = '0%';
            setTimeout(function() {
              if (timerFill && cycleInterval) {
                timerFill.style.transition = 'width ' + autoCycleDuration + 'ms linear';
                timerFill.style.width = '100%';
              }
            }, 40);
          }
        }

        function startAutoCycle() {
          stopAutoCycle();
          resetProgress();
          cycleInterval = setInterval(function () {
            var next = (currentScreen + 1) % screens.length;
            switchScreen(next);
          }, autoCycleDuration);
        }

        function stopAutoCycle() {
          if (cycleInterval) {
            clearInterval(cycleInterval);
            cycleInterval = null;
          }
          if (timerFill) {
            timerFill.style.transition = 'none';
            timerFill.style.width = '0%';
          }
        }

        features.forEach(function (ft, i) {
          ft.addEventListener('click', function () {
            switchScreen(i);
            stopAutoCycle();
          });
          ft.addEventListener('mouseenter', function () {
            switchScreen(i);
            stopAutoCycle();
          });
          ft.addEventListener('mouseleave', function () {
            startAutoCycle();
          });
        });

        navDots.forEach(function (nd, i) {
          nd.addEventListener('click', function () {
            switchScreen(i);
            stopAutoCycle();
          });
        });

        var platformSec = document.querySelector('.platform');
        if (platformSec) {
          platformSec.addEventListener('mouseenter', stopAutoCycle);
          platformSec.addEventListener('mouseleave', startAutoCycle);
        }

        startAutoCycle();
      }

      // Training Reel Slider Carousel Arrows (Section 09)
      var sliderPrev = document.getElementById('reel-slider-prev');
      var sliderNext = document.getElementById('reel-slider-next');
      var sliderTrack = document.getElementById('training-reel-grid');

      if (sliderPrev && sliderNext && sliderTrack) {
        sliderPrev.addEventListener('click', function () {
          sliderTrack.scrollBy({ left: -320, behavior: 'smooth' });
        });
        sliderNext.addEventListener('click', function () {
          sliderTrack.scrollBy({ left: 320, behavior: 'smooth' });
        });
      }
    });'''

html = re.sub(old_script_pattern, new_script_block, html, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Successfully applied HTML redesign across all 9 sections in index.html!')
