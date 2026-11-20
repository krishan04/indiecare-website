import os
import json
import re
from html.parser import HTMLParser
from build_site_helpers import get_head, get_header, get_footer, ensure_dir, strip_tags

def clean_elementor_html(html_str):
    if not html_str:
        return ""
    # Remove Elementor script tags, widget styles, and internal JSON
    cleaned = re.sub(r'<script[\s\S]*?</script>', '', html_str, flags=re.I)
    cleaned = re.sub(r'<style[\s\S]*?</style>', '', cleaned, flags=re.I)
    # Remove Elementor inner container classes that might conflict, but keep paragraphs, headings, lists, images
    return cleaned

# Load all posts
posts_by_slug = {}
all_posts_list = []
if os.path.exists('data/raw_posts'):
    for fname in sorted(os.listdir('data/raw_posts')):
        if fname.endswith('.json'):
            with open(os.path.join('data/raw_posts', fname)) as f:
                p = json.load(f)
                posts_by_slug[p['slug']] = p
                all_posts_list.append(p)

print(f"Loaded {len(all_posts_list)} posts.")

# Category map
category_names = {
    74: "Animal Welfare",
    259: "Blog",
    260: "Careers",
    73: "Dealing With Stray Dogs",
    258: "Media",
    146: "Newsletter",
    72: "Regulations",
    75: "Stray Dog Technology",
    71: "Stray Dogs & Society",
    1: "General"
}

def get_post_category(post):
    cats = post.get('categories', [])
    for c in cats:
        if c in category_names:
            return category_names[c]
    return "Animal Welfare"

# =========================================================================
# 1. BUILD HOMEPAGE (index.html)
# =========================================================================
def build_homepage():
    with open('IndieCare-Homepage-Redesign-Reference.html') as f:
        html = f.read()

    # Replacements for clean internal routes
    replacements = [
        ('https://indiecare.ai/about-us/', 'about-us/'),
        ('https://indiecare.ai/all-services/', 'all-services/'),
        ('https://indiecare.ai/stakeholders/', 'stakeholders/'),
        ('https://indiecare.ai/careers/', 'careers/'),
        ('https://indiecare.ai/projects/', 'projects/'),
        ('https://indiecare.ai/media/', 'media/'),
        ('https://indiecare.ai/stray-dog-blog/', 'stray-dog-blog/'),
        ('https://indiecare.ai/newsletters/', 'newsletters/'),
        ('https://indiecare.ai/stray-enumeration/', 'stray-enumeration/'),
        ('https://indiecare.ai/tagging-and-digital-profiling/', 'tagging-and-digital-profiling/'),
        ('https://indiecare.ai/veterinary-care-for-stray/', 'veterinary-care-for-stray/'),
        ('https://indiecare.ai/stray-vaccination/', 'stray-vaccination/'),
        ('https://indiecare.ai/stray-dog-caregiver-program/', 'stray-dog-caregiver-program/'),
        ('https://indiecare.ai/ngos/', 'ngo-partnerships-for-stray-dog-welfare/'),
        ('https://indiecare.ai/stray-adoption/', 'stray-adoption/'),
        ('https://indiecare.ai/stray-fostering/', 'stray-fostering/'),
        ('https://indiecare.ai/community-outreach/', 'community-outreach/'),
        ('https://indiecare.ai/stray-record-keeping/', 'stray-record-keeping/'),
        ('https://indiecare.ai/stray-dog-incident-reporting/', 'stray-dog-incident-reporting/'),
        ('https://indiecare.ai/governments-corporations/', 'governments-corporations/'),
        ('https://indiecare.ai/corporates-industries-campuses/', 'corporates-industries-campuses/'),
        ('https://indiecare.ai/ngos-dog-shelters/', 'ngos-dog-shelters/'),
        ('https://indiecare.ai/animal-caregivers/', 'animal-caregivers/'),
        ('https://indiecare.ai/veterinary/', 'veterinary/'),
        ('https://indiecare.ai/terms-and-conditions/', 'terms-and-conditions/'),
        ('https://indiecare.ai/privacy-policy/', 'privacy-policy/'),
        ('https://indiecare.ai/stray-dogs-at-night-how-to-avoid-accidents/', 'stray-dogs-at-night-how-to-avoid-accidents/'),
        ('https://indiecare.ai/one-health-one-deadline-indias-path-to-rabies-elimination/', 'one-health-one-deadline-indias-path-to-rabies-elimination/'),
        ('https://indiecare.ai/animal-care-jobs-in-india-join-indiecare-ai-in-mumbai/', 'animal-care-jobs-in-india-join-indiecare-ai-in-mumbai/'),
        ('https://indiecare.ai/indiecare-ai-on-the-cover-of-siliconindia-a-two-year-journey/', 'indiecare-ai-on-the-cover-of-siliconindia-a-two-year-journey/'),
    ]

    for old, new in replacements:
        html = html.replace(old, new)

    # Link css/indiecare-theme.css
    if 'css/indiecare-theme.css' not in html:
        html = html.replace('<link rel="preconnect" href="https://fonts.googleapis.com">',
                            '<link rel="stylesheet" href="css/indiecare-theme.css">\n<link rel="preconnect" href="https://fonts.googleapis.com">')

    # 1. Update navigation bar in header
    header_nav = '''<nav class="navlinks" aria-label="Main navigation">
      <a href="about-us/">About</a>
      <a href="all-services/">Solutions</a>
      <a href="stakeholders/">Stakeholders</a>
      <a href="#training">Field Training</a>
      <a href="projects/">Projects</a>
      <a href="media/">Media</a>
      <a href="careers/">Careers</a>
      <a href="stray-dog-blog/">Blogs</a>
      <a href="newsletters/">Newsletters</a>
      <a class="btn btn-primary" href="#contact">Contact Us <span class="arrow">→</span></a>
    </nav>'''
    html = re.sub(r'<nav class="navlinks" aria-label="Main navigation">[\s\S]*?</nav>', header_nav, html)

    # 2. Update Platform Showcase ("One photo. A complete digital identity")
    platform_intro_new = '''<div class="platform-intro">
          <p class="eyebrow">The IndieCare platform</p>
          <h2>One photo. A complete digital identity.</h2>
          <p>Identify each dog, maintain a verified digital profile and coordinate care, health and population management—all in one place.</p>
          <div style="display: flex; gap: 12px; flex-wrap: wrap; margin-top: 20px;">
            <a class="btn btn-primary" href="tagging-and-digital-profiling/">Explore Dog Aadhaar <span class="arrow">→</span></a>
            <a class="btn btn-outline" href="all-services/">See All 11 Services</a>
          </div>
        </div>'''
    html = re.sub(
        r'<div class="platform-intro">\s*<p class="eyebrow">The IndieCare platform</p>\s*<h2>One photo\. A complete digital identity\.</h2>[\s\S]*?<a class="btn btn-primary" href="all-services/">See how it works <span class="arrow">→</span></a>\s*</div>',
        platform_intro_new,
        html
    )

    # 3. Update Solutions Section (#solutions)
    solutions_sec_new = '''  <!-- Solutions -->
  <section class="section" id="solutions">
    <div class="container solutions">
      <div class="reveal">
        <p class="eyebrow">Our solutions</p>
        <h2>A unified approach for every stakeholder.</h2>
        <p class="muted">Dedicated workflows and platforms tailored for municipal bodies, corporate hubs, shelters, caregivers, and veterinary doctors.</p>
        <div style="margin-top: 24px; display: flex; gap: 12px; flex-wrap: wrap;">
          <a class="btn btn-primary" href="all-services/">Explore All 11 Services <span class="arrow">→</span></a>
          <a class="btn btn-outline" href="stakeholders/">View Stakeholders Hub</a>
        </div>
      </div>
      <div class="solution-grid">
        <a class="solution-card reveal" href="governments-corporations/" style="display: flex; flex-direction: column; justify-content: space-between; text-decoration: none; color: inherit; cursor: pointer; transition: transform .2s, box-shadow .2s;">
          <div>
            <div class="solution-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="22" x2="21" y2="22"/><line x1="6" y1="18" x2="6" y2="11"/><line x1="10" y1="18" x2="10" y2="11"/><line x1="14" y1="18" x2="14" y2="11"/><line x1="18" y1="18" x2="18" y2="11"/><polygon points="12 2 20 7 4 7"/></svg>
            </div>
            <h3>Municipal Bodies</h3>
            <p>Data-driven, scalable dog management for local authorities.</p>
          </div>
          <span style="display: inline-flex; align-items: center; gap: 6px; color: var(--teal); font-weight: 700; font-size: 13.5px; margin-top: 14px;">Explore municipal framework <span class="arrow">→</span></span>
        </a>
        <a class="solution-card reveal" href="corporates-industries-campuses/" style="display: flex; flex-direction: column; justify-content: space-between; text-decoration: none; color: inherit; cursor: pointer; transition: transform .2s, box-shadow .2s;">
          <div>
            <div class="solution-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2" ry="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/></svg>
            </div>
            <h3>Corporates &amp; Campuses</h3>
            <p>Safe, humane and compliant industrial sites and educational hubs.</p>
          </div>
          <span style="display: inline-flex; align-items: center; gap: 6px; color: var(--teal); font-weight: 700; font-size: 13.5px; margin-top: 14px;">Explore campus solutions <span class="arrow">→</span></span>
        </a>
        <a class="solution-card reveal" href="ngos-dog-shelters/" style="display: flex; flex-direction: column; justify-content: space-between; text-decoration: none; color: inherit; cursor: pointer; transition: transform .2s, box-shadow .2s;">
          <div>
            <div class="solution-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/></svg>
            </div>
            <h3>NGOs &amp; Shelters</h3>
            <p>Auditable digital records, rescue coordination, and care tracking.</p>
          </div>
          <span style="display: inline-flex; align-items: center; gap: 6px; color: var(--teal); font-weight: 700; font-size: 13.5px; margin-top: 14px;">Explore shelter tools <span class="arrow">→</span></span>
        </a>
        <a class="solution-card reveal" href="animal-caregivers/" style="display: flex; flex-direction: column; justify-content: space-between; text-decoration: none; color: inherit; cursor: pointer; transition: transform .2s, box-shadow .2s;">
          <div>
            <div class="solution-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>
            </div>
            <h3>Caregivers &amp; Vet Teams</h3>
            <p>Feeding logs, incident alerts, and clinical record management.</p>
          </div>
          <span style="display: inline-flex; align-items: center; gap: 6px; color: var(--teal); font-weight: 700; font-size: 13.5px; margin-top: 14px;">Explore caregiver &amp; vet tools <span class="arrow">→</span></span>
        </a>
      </div>
    </div>
  </section>'''
    html = re.sub(r'<!-- Solutions -->\s*<section class="section" id="solutions">[\s\S]*?</section>', solutions_sec_new, html)

    # 4. Update 5-Step Process
    steps_new = '''        <div class="steps">
          <a class="step" href="all-services/" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; align-items: center; transition: transform .2s;">
            <div class="step-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
            </div>
            <b>01</b><small>Site Assessment ↗</small>
          </a>
          <a class="step" href="stray-enumeration/" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; align-items: center; transition: transform .2s;">
            <div class="step-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/></svg>
            </div>
            <b>02</b><small>Enumeration ↗</small>
          </a>
          <a class="step" href="stray-vaccination/" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; align-items: center; transition: transform .2s;">
            <div class="step-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>
            </div>
            <b>03</b><small>Health &amp; Welfare ↗</small>
          </a>
          <a class="step" href="tagging-and-digital-profiling/" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; align-items: center; transition: transform .2s;">
            <div class="step-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
            </div>
            <b>04</b><small>Population Mgmt ↗</small>
          </a>
          <a class="step" href="stray-dog-incident-reporting/" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; align-items: center; transition: transform .2s;">
            <div class="step-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>
            </div>
            <b>05</b><small>Monitoring &amp; Alerts ↗</small>
          </a>
        </div>'''
    html = re.sub(r'<div class="steps">[\s\S]*?</div>\s*</div>\s*</div>\s*</section>', steps_new + '\n      </div>\n    </div>\n  </section>', html)

    # 5. Update Insights section with hub discovery buttons
    insights_buttons = '''
      <div style="display: flex; gap: 14px; margin-top: 32px; flex-wrap: wrap;">
        <a class="btn btn-primary" href="stray-dog-blog/">Explore Stray Dog Blog <span class="arrow">→</span></a>
        <a class="btn btn-outline" href="newsletters/">Read Newsletters Archive</a>
      </div>
    </div>
  </section>'''
    html = re.sub(r'</a>\s*</div>\s*</section>\s*<!-- Milestones -->', '</a>' + insights_buttons + '\n\n  <!-- Milestones -->', html)

    # 6. Update Footer to unified component
    full_footer = get_footer(0)
    footer_only = full_footer.split('</footer>')[0] + '</footer>'
    footer_only = footer_only.replace('<footer class="footer" id="contact">', '<footer class="footer">')
    html = re.sub(r'<footer>[\s\S]*?</footer>', footer_only, html)

    with open('index.html', 'w') as f:
        f.write(html)
    print("Built connected index.html successfully.")

# =========================================================================
# 2. BUILD ABOUT US (about-us/index.html)
# =========================================================================
def build_about_us():
    ensure_dir('about-us')
    head = get_head(
        title="About Us — Scientific Stray Dog Management",
        description="Learn how IndieCare AI helps cities and large institutions manage stray dogs scientifically with compassion, using AI, Machine Learning, and One Health principles.",
        canonical_url="https://indiecare.ai/about-us/",
        depth=1
    )
    header = get_header(active_nav="about", depth=1)
    footer = get_footer(depth=1)

    body = f'''
{header}

<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../">Home</a>
      <span class="sep">/</span>
      <span class="current">About Us</span>
    </nav>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow">Our Mission & Approach</div>
        <h1>Managing stray dogs scientifically, with compassion.</h1>
        <p class="lead">
          IndieCare AI is a technology platform built by IndieCare AI Solutions Private Limited. We integrate Artificial Intelligence (AI) and Machine Learning with on-ground animal welfare protocols to establish auditable, humane stray dog management.
        </p>
        <div class="page-hero-meta">
          <span class="pill">Incubated by SMILE (BMC)</span>
          <span class="pill">SINE IIT Bombay</span>
          <span class="pill">Validated by IIT Guwahati</span>
        </div>
      </div>
      <div class="page-hero-visual">
        <img src="https://indiecare.ai/wp-content/uploads/2026/07/img_-field-team.png" alt="IndieCare AI field operations team on ground" loading="lazy">
      </div>
    </div>
  </div>
</section>

<!-- Three Pillars -->
<section class="section" style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="section-head center">
      <div class="eyebrow">WHAT WE DO</div>
      <h2>Three ways we keep stray management structured.</h2>
      <p class="muted">A scientific foundation that replaces guesswork with verified data and humane field execution.</p>
    </div>

    <div class="grid-3">
      <div class="feature-card">
        <div>
          <span class="card-num">Pillar 01</span>
          <h3>Structured Approach</h3>
          <p>Scientific enumeration and individual digital profiling (Dog Aadhaar ID) with GPS geolocation, vaccination tracking, and incident logging across urban wards and industrial sites.</p>
        </div>
        <ul style="padding-left: 20px; color: var(--muted); font-size: 14px; line-height: 1.7; margin: 0;">
          <li>Individual photo & descriptor registry</li>
          <li>Sterilization & vaccination monitoring</li>
          <li>Population census & demographic baseline</li>
        </ul>
      </div>

      <div class="feature-card">
        <div>
          <span class="card-num">Pillar 02</span>
          <h3>Rabies-Risk Reduction</h3>
          <p>Targeted anti-rabies vaccination drives with verified coverage tracking to systematically protect both canine populations and human communities.</p>
        </div>
        <ul style="padding-left: 20px; color: var(--muted); font-size: 14px; line-height: 1.7; margin: 0;">
          <li>Vaccination batch records & digital certificates</li>
          <li>Bite-incident resolution & tracking</li>
          <li>Movement toward zero rabies zones</li>
        </ul>
      </div>

      <div class="feature-card">
        <div>
          <span class="card-num">Pillar 03</span>
          <h3>NAPRE-Aligned Compliance</h3>
          <p>Fully compliant with the National Action Plan for Dog Mediated Rabies Elimination (NAPRE), Animal Birth Control (ABC) Rules 2023, and PCA Act 1960.</p>
        </div>
        <ul style="padding-left: 20px; color: var(--muted); font-size: 14px; line-height: 1.7; margin: 0;">
          <li>Auditable, transparent records</li>
          <li>Municipal compliance dashboards</li>
          <li>Data-backed governance & planning</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<!-- Timeline Journey -->
<section class="section" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">Our Journey</div>
      <h2>How far we've come.</h2>
      <p class="muted">From an undeniable realization to thousands of dogs digitally enrolled across Maharashtra and Assam.</p>
    </div>

    <div class="grid-3">
      <div style="background: var(--white); border: 1px solid var(--line); border-radius: var(--radius-md); padding: 32px;">
        <span style="font-size: 12px; font-weight: 700; color: var(--teal); letter-spacing: .1em;">OCTOBER 2023</span>
        <h3 style="font-size: 22px; margin: 12px 0;">Where It Started</h3>
        <p style="color: var(--muted); font-size: 15px; line-height: 1.65;">
          A tragic, nationally-reported incident made the need for organised, scientific stray dog management impossible to ignore. Mr. Manohar Bidaye stepped out of his corporate career to study the ABC Rules and spend months on-ground with veterinarians, caregivers, and municipal commissioners.
        </p>
      </div>

      <div style="background: var(--white); border: 1px solid var(--line); border-radius: var(--radius-md); padding: 32px;">
        <span style="font-size: 12px; font-weight: 700; color: var(--teal); letter-spacing: .1em;">2024 – 2025</span>
        <h3 style="font-size: 22px; margin: 12px 0;">Founded, Then Proven</h3>
        <p style="color: var(--muted); font-size: 15px; line-height: 1.65;">
          IndieCare AI Solutions was incorporated in June 2024 to give every Indie dog a verifiable identity (Dog Aadhaar). In December 2024, Panvel Municipal Corporation completed India's first AI-assisted stray dog census, establishing a photo-verified register of every dog ward-by-ward.
        </p>
      </div>

      <div style="background: var(--white); border: 1px solid var(--line); border-radius: var(--radius-md); padding: 32px;">
        <span style="font-size: 12px; font-weight: 700; color: var(--teal); letter-spacing: .1em;">2026 & BEYOND</span>
        <h3 style="font-size: 22px; margin: 12px 0;">25,000+ Dogs Mapped</h3>
        <p style="color: var(--muted); font-size: 15px; line-height: 1.65;">
          Over 25,000 dogs across BMC wards, Panvel Corporation, corporate plants, and university campuses are now enrolled in the ecosystem. Supported by BMC's SMILE Council, IIT Bombay SINE, and research partnerships with IIT Guwahati under DBT Wellcome Trust India Alliance.
        </p>
      </div>
    </div>
  </div>
</section>

<!-- Founding Team Section -->
<section class="section" style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="section-head center">
      <div class="eyebrow">LEADERSHIP</div>
      <h2>The people behind the platform.</h2>
      <p class="muted">Bringing operations, technology, legal compliance, and animal welfare experience together.</p>
    </div>

    <div class="grid-3">
      <!-- Manohar Bidaye -->
      <div class="feature-card">
        <div>
          <div class="team-photo-wrap">
            <img src="../assets/img/team-manohar.png" alt="Manohar Bidaye" class="team-photo" loading="lazy">
          </div>
          <h3>Manohar Bidaye</h3>
          <p class="team-role">Mentor & Chief Operating Officer</p>
          <p>Business leader with over 30 years of executive experience across India & the Middle East. Former Chairman of Zicom Electronic Security Systems Ltd. Fellow Company Secretary & Law Graduate.</p>
        </div>
        <button class="btn btn-outline" data-modal-open="modal-manohar" style="width: 100%; margin-top: 16px;">View Full Profile</button>
      </div>

      <!-- Sudhan Deo -->
      <div class="feature-card">
        <div>
          <div class="team-photo-wrap">
            <img src="../assets/img/team-sudhan.png" alt="Sudhan Deo" class="team-photo" loading="lazy">
          </div>
          <h3>Sudhan Deo</h3>
          <p class="team-role">Founder Director</p>
          <p>Over 21 years of digital transformation, revenue, and product experience across Bajaj Finance, Amazon, ICICI Securities, and Disney-UTV. Dedicated animal welfare advocate.</p>
        </div>
        <button class="btn btn-outline" data-modal-open="modal-sudhan" style="width: 100%; margin-top: 16px;">View Full Profile</button>
      </div>

      <!-- Madhura Bidaye -->
      <div class="feature-card">
        <div>
          <div class="team-photo-wrap">
            <img src="../assets/img/team-madhura.png" alt="Madhura Bidaye" class="team-photo" loading="lazy">
          </div>
          <h3>Madhura Bidaye</h3>
          <p class="team-role">Founder Director</p>
          <p>Commerce & Law graduate overseeing administration, governance, and financial systems. Founder of Impact Printech, leading smart card and identity solutions nationwide.</p>
        </div>
        <button class="btn btn-outline" data-modal-open="modal-madhura" style="width: 100%; margin-top: 16px;">View Full Profile</button>
      </div>

      <!-- Deepak Jadhav -->
      <div class="feature-card">
        <div>
          <div class="team-photo-wrap">
            <img src="../assets/img/team-deepak.png" alt="Deepak Jadhav" class="team-photo" loading="lazy">
          </div>
          <h3>Deepak Jadhav</h3>
          <p class="team-role">Director</p>
          <p>35+ years of IT infrastructure and large program management. Retired Global Head of IT Infrastructure at Tata Consultancy Services (TCS) after a 25-year tenure.</p>
        </div>
        <button class="btn btn-outline" data-modal-open="modal-deepak" style="width: 100%; margin-top: 16px;">View Full Profile</button>
      </div>

      <!-- Chaitra Bidaye -->
      <div class="feature-card">
        <div>
          <div class="team-photo-wrap">
            <img src="../assets/img/team-chaitra.png" alt="Chaitra Bidaye" class="team-photo" loading="lazy">
          </div>
          <h3>Chaitra Bidaye</h3>
          <p class="team-role">Marketing Manager</p>
          <p>Postgraduate in Mass Media (Journalism & PR). Specializes in brand communications, partner outreach, and community engagement campaigns across digital channels.</p>
        </div>
        <button class="btn btn-outline" data-modal-open="modal-chaitra" style="width: 100%; margin-top: 16px;">View Full Profile</button>
      </div>

      <!-- Kunjan Trivedi -->
      <div class="feature-card">
        <div>
          <div class="team-photo-wrap">
            <img src="../assets/img/team-kunjan.png" alt="Kunjan Trivedi" class="team-photo" loading="lazy">
          </div>
          <h3>Kunjan Trivedi</h3>
          <p class="team-role">Head Compliance</p>
          <p>Qualified Company Secretary and Legal Head with 18+ years leading compliance for listed corporations and international entities. Leads municipal legal compliance at IndieCare AI.</p>
        </div>
        <button class="btn btn-outline" data-modal-open="modal-kunjan" style="width: 100%; margin-top: 16px;">View Full Profile</button>
      </div>
    </div>
  </div>
</section>


<!-- Sustainability & One Health Section -->
<section class="section" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="sustainability-split">
      <div class="sustainability-content">
        <div class="eyebrow">SUSTAINABILITY</div>
        <h2>Stray dog management, built for safer communities and safer sites.</h2>
        <p>
          IndieCare AI supports local bodies and large facilities with a structured approach to manage stray dog populations and reduce rabies risk—through scientific enumeration, tagging &amp; digital profiling (Dog Aadhaar ID), vaccination, sterilization support, behavioural change, incidence reporting, and transparent records.
        </p>
        <a href="#contact-pathways" class="btn btn-primary">Get In Touch →</a>
      </div>

      <div class="one-health-card">
        <h3>A One Health approach for stray dog management</h3>
        <p class="statute-note">
          Built in strict compliance with the Prevention of Cruelty to Animals (PCA) Act 1960, Animal Birth Control (ABC) Rules 2023, and the National Action Plan for Dog Mediated Rabies Elimination (NAPRE).
        </p>
        <ul class="one-health-list">
          <li><span class="one-health-dot"></span> Scientific estimation of stray dog population</li>
          <li><span class="one-health-dot"></span> Rabies risk-zone identification &amp; geo-tagging</li>
          <li><span class="one-health-dot"></span> Dog population management &amp; demographic monitoring</li>
          <li><span class="one-health-dot"></span> Responsible community caregiving &amp; feeding protocols</li>
          <li><span class="one-health-dot"></span> Dog bite incidence reporting &amp; resolution tracking</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<!-- Achievements & Recognition Section -->
<section class="section" style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="section-head center">
      <div class="eyebrow">CELEBRATING OUR JOURNEY</div>
      <h2>Achievements &amp; Recognition</h2>
      <p class="muted">Our SiliconIndia cover feature and national conference credentials. See the full story on our <a href="../media/" style="color: var(--teal); font-weight: 700; text-decoration: underline;">Media page</a>.</p>
    </div>

    <div class="cert-grid">
      <div class="cert-card">
        <div class="cert-thumb-wrap">
          <img src="../assets/img/cert-event.png" alt="IndieCare AI National Conference Event Certificate" class="cert-thumb" loading="lazy">
        </div>
        <div class="cert-body">
          <h3>Event Certificate</h3>
          <p>Recognition at national municipal summits, veterinary conferences, and public health governance forums across India.</p>
        </div>
      </div>

      <div class="cert-card">
        <div class="cert-thumb-wrap">
          <img src="../assets/img/cert-startup.png" alt="IndieCare AI DeepTech Startup Recognition Certificate" class="cert-thumb" loading="lazy">
        </div>
        <div class="cert-body">
          <h3>Startup Certificate</h3>
          <p>Official startup validation and deeptech animal health incubation recognition under state and academic research programs.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- Direct Contact Pathways Section -->
<section class="section" id="contact-pathways" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="contact-pathway-banner">
      <div class="contact-pathway-banner-head">
        <div class="eyebrow" style="color: var(--mint);">GET IN TOUCH</div>
        <h2>Want structured stray dog management for your city or site?</h2>
        <p>Local bodies, large corporate sites, and educational campuses: talk directly with our leadership team about scientific enumeration, Dog Aadhaar ID, and structured stray dog welfare programs.</p>
      </div>

      <div class="contact-pathway-grid">
        <div class="contact-pathway-card">
          <h4>General Enquiries</h4>
          <p class="pathway-detail">Partnerships, civic programs, campus surveys, and technology briefings.</p>
          <a href="mailto:support@indiecare.ai" class="pathway-action">
            <span>support@indiecare.ai</span>
            <span>→</span>
          </a>
        </div>

        <div class="contact-pathway-card">
          <h4>Speak To Us</h4>
          <p class="pathway-detail">Direct line to our operations desk. Active Mon–Fri, 9:00–18:00 IST.</p>
          <a href="tel:+919004843851" class="pathway-action">
            <span>+91 90048 43851</span>
            <span>→</span>
          </a>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- Dialog Modals for Team Bios (Option 2: Editorial Two-Column Split Modal — Corporate Magazine Style) -->
<dialog id="modal-manohar" class="profile-modal">
  <div class="profile-split-layout">
    <div class="profile-sidebar">
      <div class="profile-portrait-wrap">
        <img src="../assets/img/team-manohar.png" alt="Manohar Bidaye" class="profile-portrait" loading="lazy">
      </div>
      <h3 class="profile-name">Manohar Bidaye</h3>
      <div class="profile-role">Mentor & Chief Operating Officer</div>
      <div class="profile-cred-list">
        <span class="profile-cred-tag">30+ Yrs Executive Leadership</span>
        <span class="profile-cred-tag">M.Com & General Law</span>
        <span class="profile-cred-tag">Senior Member, ICSI (1989)</span>
        <span class="profile-cred-tag">Former Chairman, Zicom Security</span>
        <span class="profile-cred-tag">Trained 100,000+ Students (ASTM)</span>
      </div>
      <div class="profile-sidebar-footer">
        <span></span> IndieCare AI Leadership
      </div>
    </div>
    <div class="profile-main-pane">
      <button class="profile-modal-close" data-modal-close aria-label="Close profile modal">✕</button>
      <div class="profile-eyebrow">LEADERSHIP PROFILE</div>
      <h4 class="profile-quote">"Leveraging 30+ years of security systems leadership to make stray dog management accountable, scalable, and humane."</h4>
      <div class="profile-body-text">
        <p>Manohar Bidaye is a seasoned business leader with over 30 years of executive experience in the electronic safety and security industry across India and the Middle East. He currently serves as Mentor and Chief Operating Officer at IndieCare AI, focusing on deploying artificial intelligence and structured operational systems to make stray dog management measurable, scalable, and compassionate.</p>
        <p>He holds a Master's degree in Commerce from the University of Mumbai, is a Senior Member of the Institute of Company Secretaries of India since 1989, and holds a degree in General Law. As Chairman of Zicom Electronic Security Systems Limited, he played a pivotal role in building one of India's and the GCC's foremost electronic security brands.</p>
        <p>Through ASTM Skills Pvt. Ltd., he has spearheaded nationwide workforce development programs that successfully trained over one lakh students for security careers.</p>
      </div>
      <div class="profile-highlight-box">
        <h5>Executive Focus</h5>
        <p>Operational scale, AI surveillance integration, municipal compliance, and national workforce development.</p>
      </div>
    </div>
  </div>
</dialog>

<dialog id="modal-sudhan" class="profile-modal">
  <div class="profile-split-layout">
    <div class="profile-sidebar">
      <div class="profile-portrait-wrap">
        <img src="../assets/img/team-sudhan.png" alt="Sudhan Deo" class="profile-portrait" loading="lazy">
      </div>
      <h3 class="profile-name">Sudhan Deo</h3>
      <div class="profile-role">Founder Director</div>
      <div class="profile-cred-list">
        <span class="profile-cred-tag">21+ Yrs Digital Transformation</span>
        <span class="profile-cred-tag">Ex-Amazon & Bajaj Finance</span>
        <span class="profile-cred-tag">Ex-ICICI Securities & Disney-UTV</span>
        <span class="profile-cred-tag">Digital Growth & Revenue Head</span>
        <span class="profile-cred-tag">Humane Animal Welfare Advocate</span>
      </div>
      <div class="profile-sidebar-footer">
        <span></span> IndieCare AI Leadership
      </div>
    </div>
    <div class="profile-main-pane">
      <button class="profile-modal-close" data-modal-close aria-label="Close profile modal">✕</button>
      <div class="profile-eyebrow">LEADERSHIP PROFILE</div>
      <h4 class="profile-quote">"Combining 21+ years of digital growth and commercial rigor with relentless on-ground empathy for street dogs."</h4>
      <div class="profile-body-text">
        <p>Sudhan Deo brings over 21 years of executive experience leading Digital Marketing, eCommerce Revenue, and Digital Transformation. Spanning high-growth organizations such as Bajaj Finance, ICICI Securities, McDonald's, Amazon, and Disney-UTV, Sudhan has held leadership positions as Head of Growth, Digital Business Head, and Marketing Head.</p>
        <p>Driven by deep empathy for street animals, Sudhan combines commercial technology expertise with active ground welfare. He spearheads educational workshops, community spay-neuter campaigns, and public awareness initiatives advocating for science-backed humane treatment of indie dogs across Indian urban landscapes.</p>
      </div>
      <div class="profile-highlight-box">
        <h5>Executive Focus</h5>
        <p>Digital transformation, municipal partner acquisition, community caregiver mobilization, and adoption technology.</p>
      </div>
    </div>
  </div>
</dialog>

<dialog id="modal-madhura" class="profile-modal">
  <div class="profile-split-layout">
    <div class="profile-sidebar">
      <div class="profile-portrait-wrap">
        <img src="../assets/img/team-madhura.png" alt="Madhura Bidaye" class="profile-portrait" loading="lazy">
      </div>
      <h3 class="profile-name">Madhura Bidaye</h3>
      <div class="profile-role">Founder Director</div>
      <div class="profile-cred-list">
        <span class="profile-cred-tag">Commerce & Law Graduate</span>
        <span class="profile-cred-tag">Founder, Impact Printech (2001)</span>
        <span class="profile-cred-tag">National Identity & Smart Cards</span>
        <span class="profile-cred-tag">BCAS Security Projects</span>
        <span class="profile-cred-tag">Governance & Financial Systems</span>
      </div>
      <div class="profile-sidebar-footer">
        <span></span> IndieCare AI Leadership
      </div>
    </div>
    <div class="profile-main-pane">
      <button class="profile-modal-close" data-modal-close aria-label="Close profile modal">✕</button>
      <div class="profile-eyebrow">LEADERSHIP PROFILE</div>
      <h4 class="profile-quote">"Establishing transparent governance, smart card identity systems, and institutional compliance across urban deployments."</h4>
      <div class="profile-body-text">
        <p>Madhura Bidaye is a commerce and law graduate overseeing administration, governance, and financial management at IndieCare AI. In 2001, she founded Impact Printech Pvt. Ltd., pioneering smart card, digital identity, and access control solutions across India.</p>
        <p>Her track record includes executing mission-critical national identity projects such as PAN cards, EPFO smart cards, and high-security access credentials for the Bureau of Civil Aviation Security (BCAS). At IndieCare AI, she ensures institutional governance, rigorous statutory compliance, and transparent financial stewardship.</p>
      </div>
      <div class="profile-highlight-box">
        <h5>Executive Focus</h5>
        <p>Financial administration, smart card identity infrastructure, statutory governance, and corporate oversight.</p>
      </div>
    </div>
  </div>
</dialog>

<dialog id="modal-deepak" class="profile-modal">
  <div class="profile-split-layout">
    <div class="profile-sidebar">
      <div class="profile-portrait-wrap">
        <img src="../assets/img/team-deepak.png" alt="Deepak Jadhav" class="profile-portrait" loading="lazy">
      </div>
      <h3 class="profile-name">Deepak Jadhav</h3>
      <div class="profile-role">Director</div>
      <div class="profile-cred-list">
        <span class="profile-cred-tag">35+ Yrs Enterprise IT</span>
        <span class="profile-cred-tag">Retired Global Head IT, TCS (25 Yrs)</span>
        <span class="profile-cred-tag">Mission-Critical Infrastructure</span>
        <span class="profile-cred-tag">Cloud Delivery & Incident Management</span>
        <span class="profile-cred-tag">DeepTech Systems Architecture</span>
      </div>
      <div class="profile-sidebar-footer">
        <span></span> IndieCare AI Leadership
      </div>
    </div>
    <div class="profile-main-pane">
      <button class="profile-modal-close" data-modal-close aria-label="Close profile modal">✕</button>
      <div class="profile-eyebrow">LEADERSHIP PROFILE</div>
      <h4 class="profile-quote">"Architecting enterprise-grade cloud reliability and high-availability infrastructure for mission-critical citywide platforms."</h4>
      <div class="profile-body-text">
        <p>Deepak Jadhav is an enterprise IT infrastructure leader with 35+ years of distinguished experience across large-scale systems delivery, high-availability architecture, and incident management. He retired as Global Head of IT Infrastructure at Tata Consultancy Services (TCS) following an impactful 25-year tenure.</p>
        <p>Deepak brings world-class enterprise engineering, ISO-grade reliability, and cloud governance to IndieCare AI's municipal and corporate animal management technology platforms.</p>
      </div>
      <div class="profile-highlight-box">
        <h5>Executive Focus</h5>
        <p>Cloud infrastructure, ISO standards, disaster recovery, large-scale data integrity, and IoT field sensor networks.</p>
      </div>
    </div>
  </div>
</dialog>

<dialog id="modal-chaitra" class="profile-modal">
  <div class="profile-split-layout">
    <div class="profile-sidebar">
      <div class="profile-portrait-wrap">
        <img src="../assets/img/team-chaitra.png" alt="Chaitra Bidaye" class="profile-portrait" loading="lazy">
      </div>
      <h3 class="profile-name">Chaitra Bidaye</h3>
      <div class="profile-role">Marketing Manager</div>
      <div class="profile-cred-list">
        <span class="profile-cred-tag">Postgraduate in Mass Media (PR & Journalism)</span>
        <span class="profile-cred-tag">Political Science Graduate</span>
        <span class="profile-cred-tag">Brand Strategy & Communications</span>
        <span class="profile-cred-tag">Community Outreach Campaigns</span>
        <span class="profile-cred-tag">Digital & Partner Engagement</span>
      </div>
      <div class="profile-sidebar-footer">
        <span></span> IndieCare AI Leadership
      </div>
    </div>
    <div class="profile-main-pane">
      <button class="profile-modal-close" data-modal-close aria-label="Close profile modal">✕</button>
      <div class="profile-eyebrow">LEADERSHIP PROFILE</div>
      <h4 class="profile-quote">"Uniting communities, civic corporations, and volunteers through transparent storytelling and strategic outreach."</h4>
      <div class="profile-body-text">
        <p>Chaitra Bidaye holds a background in Political Science and a postgraduate degree in Mass Media specializing in Journalism and Public Relations. She heads IndieCare AI's marketing communications, partner outreach, and community engagement campaigns.</p>
        <p>Her work bridges field teams, municipal stakeholders, corporate sponsors, and local residents to build cooperative, compassionate stray animal welfare ecosystems across Indian cities.</p>
      </div>
      <div class="profile-highlight-box">
        <h5>Executive Focus</h5>
        <p>Public relations, municipal communications, partner alignment, caregiver outreach, and campaign strategy.</p>
      </div>
    </div>
  </div>
</dialog>

<dialog id="modal-kunjan" class="profile-modal">
  <div class="profile-split-layout">
    <div class="profile-sidebar">
      <div class="profile-portrait-wrap">
        <img src="../assets/img/team-kunjan.png" alt="Kunjan Trivedi" class="profile-portrait" loading="lazy">
      </div>
      <h3 class="profile-name">Kunjan Trivedi</h3>
      <div class="profile-role">Head Compliance</div>
      <div class="profile-cred-list">
        <span class="profile-cred-tag">Qualified Company Secretary</span>
        <span class="profile-cred-tag">18+ Yrs Corporate Legal Head</span>
        <span class="profile-cred-tag">Listed Corporation Governance</span>
        <span class="profile-cred-tag">ABC Rules 2023 & PCA Act 1960</span>
        <span class="profile-cred-tag">NAPRE & Municipal Frameworks</span>
      </div>
      <div class="profile-sidebar-footer">
        <span></span> IndieCare AI Leadership
      </div>
    </div>
    <div class="profile-main-pane">
      <button class="profile-modal-close" data-modal-close aria-label="Close profile modal">✕</button>
      <div class="profile-eyebrow">LEADERSHIP PROFILE</div>
      <h4 class="profile-quote">"Ensuring every citywide survey and ABC program strictly satisfies federal animal welfare law and municipal frameworks."</h4>
      <div class="profile-body-text">
        <p>Kunjan Trivedi is a qualified Company Secretary with over 18 years of experience serving as Legal Head and Compliance Officer for listed public corporations and international organizations.</p>
        <p>At IndieCare AI, Kunjan oversees legal frameworks and statutory adherence, ensuring that all municipal enumeration programs, stakeholder partnerships, and animal birth control procedures strictly align with the Animal Birth Control (ABC) Rules 2023, The Prevention of Cruelty to Animals (PCA) Act 1960, and National Action Plan for Rabies Elimination (NAPRE) mandates.</p>
      </div>
      <div class="profile-highlight-box">
        <h5>Executive Focus</h5>
        <p>Statutory compliance, Animal Birth Control (ABC) Rules 2023, PCA Act 1960, and NAPRE legal frameworks.</p>
      </div>
    </div>
  </div>
</dialog>

{footer}
'''

    full_page = head + body
    with open('about-us/index.html', 'w') as f:
        f.write(full_page)
    print("Built about-us/index.html")

print("Core page builders compiled successfully.")
