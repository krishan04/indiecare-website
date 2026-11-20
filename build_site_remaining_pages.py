import os
import json
import re
from build_site_helpers import get_head, get_header, get_footer, ensure_dir, strip_tags, clean_elementor_html

# Load all posts
all_posts = []
posts_by_slug = {}
if os.path.exists('data/raw_posts'):
    for fname in sorted(os.listdir('data/raw_posts')):
        if fname.endswith('.json'):
            with open(os.path.join('data/raw_posts', fname)) as f:
                p = json.load(f)
                posts_by_slug[p['slug']] = p
                all_posts.append(p)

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

def get_cat(post):
    for c in post.get('categories', []):
        if c in category_names:
            return category_names[c]
    return "Animal Welfare"

def format_date(iso_str):
    if not iso_str: return "2026"
    parts = iso_str.split('T')[0].split('-')
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    try:
        y, m, d = parts[0], int(parts[1]), parts[2]
        return f"{d} {months[m-1]} {y}"
    except:
        return iso_str[:10]

# =========================================================================
# BUILD CAREERS PAGE (careers/index.html)
# =========================================================================
def build_careers():
    ensure_dir('careers')
    head = get_head(
        title="Careers — Join the Mission to Protect Community Strays",
        description="Help build the system that gives every stray a name. Explore open roles in animal welfare, field operations, and accounting at IndieCare AI in Mumbai.",
        canonical_url="https://indiecare.ai/careers/",
        depth=1
    )
    header = get_header(active_nav="careers", depth=1)
    footer = get_footer(depth=1)

    body = f'''
{header}

<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../">Home</a>
      <span class="sep">/</span>
      <span class="current">Careers</span>
    </nav>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow">CAREERS AT INDIECARE AI</div>
        <h1>Help build the system that gives every stray a name.</h1>
        <p class="lead">
          IndieCare AI blends on-ground welfare programmes with AI-powered tracking. Join a small, committed team doing serious, scientific work — with real dogs, real cities, and real outcomes.
        </p>
        <div style="display: flex; gap: 14px; flex-wrap: wrap;">
          <a class="btn btn-primary" href="#open-roles">See Open Roles <span class="arrow">↓</span></a>
          <a class="btn btn-outline" href="#how-we-work">How We Work</a>
        </div>
      </div>
      <div class="page-hero-visual">
        <img src="https://indiecare.ai/wp-content/uploads/2026/07/img_-field-team.png" alt="IndieCare AI field team members in branded shirts conducting community stray animal welfare" loading="lazy">
      </div>
    </div>
  </div>
</section>

<!-- Values Section -->
<section class="section" id="how-we-work" style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="section-head center">
      <div class="eyebrow">HOW WE WORK</div>
      <h2>Four things we won't compromise on.</h2>
      <p class="muted">Our core tenets guide every field survey, algorithm update, and clinical partnership.</p>
    </div>

    <div class="grid-4">
      <div style="background: var(--paper); border: 1px solid var(--line); border-radius: var(--radius-md); padding: 32px 24px;">
        <div style="font-size: 28px; margin-bottom: 14px;">🐾</div>
        <h3 style="font-size: 20px; margin-bottom: 10px;">Compassion First</h3>
        <p style="color: var(--muted); font-size: 14.5px; line-height: 1.6; margin: 0;">It all starts with the dog. If you genuinely love animals and care about their well-being, you'll feel right at home here.</p>
      </div>

      <div style="background: var(--paper); border: 1px solid var(--line); border-radius: var(--radius-md); padding: 32px 24px;">
        <div style="font-size: 28px; margin-bottom: 14px;">🔬</div>
        <h3 style="font-size: 20px; margin-bottom: 10px;">Science Over Guesswork</h3>
        <p style="color: var(--muted); font-size: 14.5px; line-height: 1.6; margin: 0;">We count, map, and track everything with verified data so your daily effort is backed by undeniable numbers.</p>
      </div>

      <div style="background: var(--paper); border: 1px solid var(--line); border-radius: var(--radius-md); padding: 32px 24px;">
        <div style="font-size: 28px; margin-bottom: 14px;">📍</div>
        <h3 style="font-size: 20px; margin-bottom: 10px;">On Ground, On Record</h3>
        <p style="color: var(--muted); font-size: 14.5px; line-height: 1.6; margin: 0;">Real days spent in the field, logged on simple digital records. You see the immediate, tangible impact you make.</p>
      </div>

      <div style="background: var(--paper); border: 1px solid var(--line); border-radius: var(--radius-md); padding: 32px 24px;">
        <div style="font-size: 28px; margin-bottom: 14px;">🤝</div>
        <h3 style="font-size: 20px; margin-bottom: 10px;">One Health, One Team</h3>
        <p style="color: var(--muted); font-size: 14.5px; line-height: 1.6; margin: 0;">Veterinarians, field crews, and software engineers working shoulder-to-shoulder on one collaborative mission.</p>
      </div>
    </div>
  </div>
</section>

<!-- Note From Mentor & COO -->
<section class="section" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container" style="max-width: 900px;">
    <div style="background: var(--pale); border-left: 5px solid var(--teal); border-radius: var(--radius-md); padding: 44px 48px; box-shadow: 0 10px 30px #10283108;">
      <div class="eyebrow">A NOTE FROM OUR MENTOR & COO</div>
      <blockquote style="margin: 0; padding: 0; font-family: var(--serif); font-size: 22px; line-height: 1.6; color: var(--ink); font-style: italic;">
        “Every Indie deserves to be counted and cared for. At IndieCare AI, we’re building more than a platform—we’re creating a future where every free-roaming dog has an identity, a caregiver and a fair chance to live with dignity. If you’ve ever wanted to make a lasting difference for the animals around you, this is where that journey begins.”
      </blockquote>
      <div style="margin-top: 24px; font-weight: 700; color: var(--teal); font-size: 16px;">
        — Manohar Bidaye, Mentor & Chief Operating Officer
      </div>
    </div>
  </div>
</section>

<!-- Life at IndieCare & Career Growth -->
<section class="section" style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="case-study-grid">
      <div>
        <div class="eyebrow">LIFE AT INDIECARE</div>
        <h2>Some days a laptop. Some days a leash.</h2>
        <p class="muted" style="margin-bottom: 24px;">
          No two weeks look the same. One project might take you to a 500-acre coastal refinery, the next to a bustling city ward, a busy port, or a university campus. Whoever joins spends meaningful time on the ground, close to the work that counts.
        </p>
        <div style="display: grid; gap: 14px;">
          <div style="background: var(--paper); border: 1px solid var(--line); border-radius: var(--radius-sm); padding: 18px 22px;">
            <strong style="color: var(--teal); font-size: 15px;">Industrial Refineries:</strong> Managing dog safety inside high-risk manufacturing plants.
          </div>
          <div style="background: var(--paper); border: 1px solid var(--line); border-radius: var(--radius-sm); padding: 18px 22px;">
            <strong style="color: var(--teal); font-size: 15px;">City Municipal Wards:</strong> Running photo census surveys and community feeding zones.
          </div>
          <div style="background: var(--paper); border: 1px solid var(--line); border-radius: var(--radius-sm); padding: 18px 22px;">
            <strong style="color: var(--teal); font-size: 15px;">University Campuses:</strong> Partnering with student bodies and campus security for bite-free zones.
          </div>
        </div>
      </div>
      <div>
        <div class="eyebrow">CAREER GROWTH & LEARNING</div>
        <h2>Learn by doing. Grow by impact.</h2>
        <p class="muted" style="margin-bottom: 20px;">
          Gain hands-on experience through India’s first AI-based stray dog management initiative. You will develop practical mastery in:
        </p>
        <div style="display: flex; flex-wrap: wrap; gap: 10px;">
          <span class="stat-pill">Field Surveys</span>
          <span class="stat-pill">Data Collection</span>
          <span class="stat-pill">AI Tech Exposure</span>
          <span class="stat-pill">Structured Dog Handling</span>
          <span class="stat-pill">Animal Welfare Protocols</span>
          <span class="stat-pill">Urban Governance</span>
          <span class="stat-pill">Smart City Integration</span>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- Open Roles Section -->
<section class="section" id="open-roles" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container" style="max-width: 980px;">
    <div class="section-head center">
      <div class="eyebrow">OPEN POSITIONS</div>
      <h2>Current Opportunities at IndieCare AI</h2>
      <p class="muted">Based in Mumbai, Maharashtra. Apply directly to our HR team.</p>
    </div>

    <!-- Role 1 -->
    <div class="job-card">
      <div class="job-card-head">
        <div>
          <h3>Animal Welfare Associate</h3>
          <div class="meta">
            <span>📍 Mumbai, Maharashtra</span>
            <span>⏱ Full Time</span>
            <span>🎯 All-Year Hiring</span>
          </div>
        </div>
        <a class="btn btn-primary" href="mailto:hr@indiecare.ai?subject=Application:%20Animal%20Welfare%20Associate">Apply Via Email <span class="arrow">→</span></a>
      </div>
      <p style="color: var(--muted); font-size: 15px; line-height: 1.65;">
        This is the role we hire for all year round. We are looking for individuals passionate about field operations, animal welfare, and hands-on execution.
      </p>
      <h4 style="font-size: 16px; margin: 18px 0 10px;">What We Look For:</h4>
      <ul style="color: var(--muted); font-size: 14.5px; line-height: 1.7; margin: 0 0 20px 20px;">
        <li>Graduate — Zoology preferred, but any genuine animal lover from any academic discipline is welcome</li>
        <li>Unconditional compassion and love for street dogs</li>
        <li>Comfortable working on-ground in diverse outdoor field environments</li>
        <li>Excited to build alongside a high-growth AI startup</li>
        <li>Proactive, responsible, and eager to learn</li>
      </ul>
      <div style="font-size: 13.5px; color: var(--teal); font-weight: 700;">
        Contact HR: hr@indiecare.ai · Phone: +91 90048 43851
      </div>
    </div>

    <!-- Role 2 -->
    <div class="job-card">
      <div class="job-card-head">
        <div>
          <h3>MIS / Accounts Manager</h3>
          <div class="meta">
            <span>📍 Mumbai, Maharashtra</span>
            <span>⏱ Full Time</span>
            <span>💼 5–8 Years Experience</span>
          </div>
        </div>
        <a class="btn btn-primary" href="mailto:hr@indiecare.ai?subject=Application:%20MIS/Accounts%20Manager">Apply Via Email <span class="arrow">→</span></a>
      </div>
      <p style="color: var(--muted); font-size: 15px; line-height: 1.65;">
        Manage accounts, ledgers, statutory compliance, and operational MIS reports, liaisoning closely with field operations.
      </p>
      <h4 style="font-size: 16px; margin: 18px 0 10px;">Key Responsibilities & Requirements:</h4>
      <ul style="color: var(--muted); font-size: 14.5px; line-height: 1.7; margin: 0 0 20px 20px;">
        <li>B.Com / M.Com with 5–8 years of experience in Accounts & MIS</li>
        <li>Maintain financial records, prepare daily/monthly MIS reports, manage invoicing and reconciliations</li>
        <li>Ensure compliance across GST, TDS, audits, and statutory filings</li>
        <li>Strong Excel and financial modeling proficiency</li>
      </ul>
      <div style="font-size: 13.5px; color: var(--teal); font-weight: 700;">
        Contact HR: hr@indiecare.ai · Phone: +91 90048 43851
      </div>
    </div>
  </div>
</section>

<!-- Application Process -->
<section class="section" style="background: var(--white);">
  <div class="container" style="max-width: 900px;">
    <div class="section-head center">
      <div class="eyebrow">HIRING PROCESS</div>
      <h2>A simple, transparent way in.</h2>
    </div>

    <div class="hiring-steps-grid" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 16px; text-align: center;">
      <div style="background: var(--paper); padding: 22px 14px; border-radius: var(--radius-sm); border: 1px solid var(--line);">
        <div style="font-weight: 800; color: var(--teal); font-size: 20px; margin-bottom: 6px;">01</div>
        <strong style="display: block; font-size: 14px; margin-bottom: 6px;">Send Resume</strong>
        <p style="font-size: 12px; color: var(--muted); margin: 0;">Email hr@indiecare.ai with role in subject.</p>
      </div>
      <div style="background: var(--paper); padding: 22px 14px; border-radius: var(--radius-sm); border: 1px solid var(--line);">
        <div style="font-weight: 800; color: var(--teal); font-size: 20px; margin-bottom: 6px;">02</div>
        <strong style="display: block; font-size: 14px; margin-bottom: 6px;">We Review</strong>
        <p style="font-size: 12px; color: var(--muted); margin: 0;">Our team evaluates every single submission.</p>
      </div>
      <div style="background: var(--paper); padding: 22px 14px; border-radius: var(--radius-sm); border: 1px solid var(--line);">
        <div style="font-weight: 800; color: var(--teal); font-size: 20px; margin-bottom: 6px;">03</div>
        <strong style="display: block; font-size: 14px; margin-bottom: 6px;">Intro Call</strong>
        <p style="font-size: 12px; color: var(--muted); margin: 0;">A friendly chat about your passion & fit.</p>
      </div>
      <div style="background: var(--paper); padding: 22px 14px; border-radius: var(--radius-sm); border: 1px solid var(--line);">
        <div style="font-weight: 800; color: var(--teal); font-size: 20px; margin-bottom: 6px;">04</div>
        <strong style="display: block; font-size: 14px; margin-bottom: 6px;">Shortlist</strong>
        <p style="font-size: 12px; color: var(--muted); margin: 0;">Structured interview in person or virtual.</p>
      </div>
      <div style="background: var(--pale); padding: 22px 14px; border-radius: var(--radius-sm); border: 1px solid #16867530;">
        <div style="font-weight: 800; color: var(--teal); font-size: 20px; margin-bottom: 6px;">05</div>
        <strong style="display: block; font-size: 14px; margin-bottom: 6px; color: var(--teal);">Join Us</strong>
        <p style="font-size: 12px; color: var(--ink); margin: 0;">Begin where the work makes real change.</p>
      </div>
    </div>
  </div>
</section>

{footer}
'''

    with open('careers/index.html', 'w') as f:
        f.write(head + body)
    print("Built careers/index.html")

# =========================================================================
# BUILD PROJECTS PAGE (projects/index.html)
# =========================================================================
def build_projects():
    ensure_dir('projects')
    head = get_head(
        title="Projects & Evidence — Proven Stray Dog Management",
        description="Case studies of IndieCare AI deployments: Panvel Municipal Corporation first AI census and IIT Guwahati research project under DBT Wellcome Trust.",
        canonical_url="https://indiecare.ai/projects/",
        depth=1
    )
    header = get_header(active_nav="projects", depth=1)
    footer = get_footer(depth=1)

    body = f'''
{header}

<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../">Home</a>
      <span class="sep">/</span>
      <span class="current">Projects</span>
    </nav>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow">FIELD CASE STUDIES</div>
        <h1>Deployments & Documented Evidence.</h1>
        <p class="lead">
          Real on-ground implementations across municipal corporations, institutional campuses, and academic research partnerships in Maharashtra and Assam.
        </p>
        <div class="page-hero-meta">
          <span class="pill">25,000+ Dogs Mapped</span>
          <span class="pill">First AI Survey in India</span>
          <span class="pill">Academic Validation</span>
        </div>
      </div>
      <div class="page-hero-visual">
        <img src="https://indiecare.ai/wp-content/uploads/2026/02/WhatsApp-Image-2026-02-07-at-9.07.37-AM-1-1-700x700.jpeg" alt="Field project implementation" loading="lazy">
      </div>
    </div>
  </div>
</section>

<!-- Featured Project 1: Panvel -->
<section class="section" style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="case-study">
      <div class="case-study-grid">
        <div>
          <div class="eyebrow">MUNICIPAL DEPLOYMENT</div>
          <h3>Panvel Municipal Corporation Survey Project</h3>
          <p style="color: var(--muted); font-size: 16px; line-height: 1.7; margin-bottom: 18px;">
            A comprehensive survey using the IndieCare AI platform was undertaken across the administrative wards of Panvel Municipal Corporation, Maharashtra. The project mapped free-roaming dogs across residential neighborhoods, industrial belts, slums, and surrounding rural villages.
          </p>
          <div style="background: var(--paper); border: 1px solid var(--line); border-radius: var(--radius-sm); padding: 22px; margin-bottom: 24px;">
            <h4 style="font-size: 15px; margin: 0 0 10px; color: var(--teal);">How the Survey Was Executed:</h4>
            <ul style="color: var(--muted); font-size: 14.5px; line-height: 1.7; margin: 0 0 0 20px;">
              <li>Field researchers navigated predetermined routes on motorcycles at steady speeds (~20 km/h) during peak morning activity and evening feeding hours.</li>
              <li>High-density zones—such as fish markets, slaughterhouses, crematoriums, hospitals, and railway stations—were systematically mapped.</li>
              <li>Researchers used the IndieCare AI Mobile App for real-time photo recording, physical attribute classification (age, sex, size, coat color), trap-shy/trap-eager traits, and GPS mapping.</li>
              <li>Exclusively free-roaming stray dogs were recorded; pet animals were excluded.</li>
            </ul>
          </div>
          <div class="stat-pill-row">
            <span class="stat-pill"><strong>Status:</strong> Completed & Verified</span>
            <span class="stat-pill"><strong>Report Submitted:</strong> To Commissioner Shri Mangesh Chitale</span>
            <span class="stat-pill"><strong>Impact:</strong> 25,000+ Enrolled Dogs</span>
          </div>
        </div>
        <div>
          <div style="border-radius: var(--radius-md); overflow: hidden; background: #183a37; margin-bottom: 20px;">
            <img src="https://indiecare.ai/wp-content/uploads/2026/02/WhatsApp-Image-2026-02-07-at-9.07.36-AM-2-700x700.jpeg" alt="Panvel project survey documentation" style="width: 100%; height: 100%; object-fit: cover;">
          </div>
          <div style="background: var(--pale); border: 1px solid #16867530; border-radius: var(--radius-sm); padding: 18px; text-align: center;">
            <strong style="color: var(--teal); font-size: 14px;">First AI Survey Report in India</strong>
            <p style="font-size: 13px; color: var(--muted); margin: 6px 0 0;">Team IndieCare submitted the verified population register directly to Panvel Municipal Corporation leadership.</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- Featured Project 2: IIT Guwahati -->
<section class="section" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="case-study">
      <div class="case-study-grid">
        <div>
          <div class="eyebrow">ACADEMIC RESEARCH COLLABORATION</div>
          <h3>IIT Guwahati Research Project — Udalguri District, Assam</h3>
          <p style="color: var(--muted); font-size: 16px; line-height: 1.7; margin-bottom: 18px;">
            Deployed the IndieCare AI Platform for the Indian Institute of Technology Guwahati (IITG) to undertake a pioneering research project under the DBT Wellcome Trust India Alliance.
          </p>
          <p style="color: var(--muted); font-size: 15px; line-height: 1.7; margin-bottom: 20px;">
            The research conducts scientific enumeration, longitudinal health tracking, and demographic record maintenance for an estimated ~2,000 free-roaming dogs across Udalguri District in Assam. The entire research workflow is managed end-to-end through the IndieCare AI mobile application and central cloud portal.
          </p>
          <div class="stat-pill-row">
            <span class="stat-pill"><strong>Partner:</strong> IIT Guwahati</span>
            <span class="stat-pill"><strong>Sponsor:</strong> DBT Wellcome Trust India Alliance</span>
            <span class="stat-pill"><strong>Target:</strong> ~2,000 Free-Roaming Dogs</span>
          </div>
        </div>
        <div style="border-radius: var(--radius-md); overflow: hidden; background: #183a37;">
          <img src="https://indiecare.ai/wp-content/uploads/2026/03/Scientific-Enumeration-Survey-1.jpg" alt="IIT Guwahati research survey" style="width: 100%; height: 100%; object-fit: cover;">
        </div>
      </div>
    </div>
  </div>
</section>

{footer}
'''

    with open('projects/index.html', 'w') as f:
        f.write(head + body)
    print("Built projects/index.html")

# =========================================================================
# BUILD MEDIA PAGE (media/index.html)
# =========================================================================
def build_media():
    ensure_dir('media')
    head = get_head(
        title="Media & Press Coverage — SiliconIndia AI Company of the Year 2026 — IndieCare AI",
        description="IndieCare AI named AI Company of the Year 2026 by SiliconIndia Magazine. Explore cover stories, award certificates, regional newspaper coverage in Loksatta and Lokmat, print magazine editions, and media kit.",
        canonical_url="https://indiecare.ai/media/",
        depth=1
    )
    header = get_header(active_nav="media", depth=1)
    footer = get_footer(depth=1)

    body = f'''
{header}

<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../">Home</a>
      <span class="sep">/</span>
      <span class="current">Media</span>
    </nav>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow">IN THE MEDIA & RECOGNITION</div>
        <h1>On the Cover of SiliconIndia: AI Company of the Year, 2026.</h1>
        <p class="lead">
          IndieCare AI has been recognized by SiliconIndia Magazine as the AI Company of the Year — AI-Powered Stray Animal Management Platform. Explore our special edition cover story, award certification, regional newspaper coverage, and print edition archive.
        </p>
        <div class="page-hero-meta">
          <span class="pill">SiliconIndia AI Company of the Year</span>
          <span class="pill">Loksatta & Lokmat Coverage</span>
          <span class="pill">Panvel Census Milestones</span>
        </div>
      </div>
      <div class="page-hero-visual" style="background: radial-gradient(circle at 50% 50%, #204d49 0%, #102831 100%); display: flex; align-items: center; justify-content: center; padding: 24px; min-height: 380px;">
        <img src="https://indiecare.ai/wp-content/uploads/2026/07/img_-siliconindia-cover-jul-2026-244x300.png" alt="SiliconIndia Magazine Cover featuring Manohar Bidaye and IndieCare AI" style="max-height: 340px; width: auto; object-fit: contain; border-radius: var(--radius-sm); box-shadow: 0 16px 36px rgba(0,0,0,0.4);" loading="lazy">
      </div>
    </div>
  </div>
</section>

<!-- Featured In Media Logos Strip -->
<section style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div style="text-align: center; padding-top: 32px;">
      <span style="font-size: 11px; font-weight: 700; letter-spacing: .2em; color: var(--muted); text-transform: uppercase;">WHERE INDIECARE AI HAS BEEN FEATURED</span>
    </div>
    <div class="media-logos-strip">
      <div class="media-logo-item">
        <img src="https://indiecare.ai/wp-content/uploads/2026/07/logo-silicon.png" alt="SiliconIndia logo" loading="lazy">
      </div>
      <div class="media-logo-item">
        <img src="https://indiecare.ai/wp-content/uploads/2026/07/logo-loksatta.png" alt="Loksatta logo" loading="lazy">
      </div>
      <div class="media-logo-item">
        <img src="https://indiecare.ai/wp-content/uploads/2026/07/logo-lokmat.png" alt="Lokmat logo" loading="lazy">
      </div>
    </div>
  </div>
</section>

<!-- SiliconIndia Award & Cover Story Showcase -->
<section class="section" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="media-cover-card" style="margin-bottom: 0;">
      <div>
        <span style="font-size: 11px; font-weight: 700; letter-spacing: .2em; color: var(--mint); text-transform: uppercase;">RECOGNITION · SPECIAL EDITION</span>
        <h2 style="margin: 16px 0 20px;">AI Company of the Year, 2026.</h2>
        <p style="color: #d1e5e0; font-size: 16px; line-height: 1.7;">
          SiliconIndia Magazine honours IndieCare AI as <strong>AI Company of the Year — AI-Powered Stray Animal Management Platform, 2026</strong>. Manohar Bidaye, Mentor & COO at IndieCare AI, features on the cover of SiliconIndia Technology’s AI Special Edition — <em>“Building a Digital Future for Humane Stray Animal Management”</em>.
        </p>
        
        <div class="media-quote-box">
          <blockquote>
            “Through this Award, we acknowledge and applaud the company’s myriad services and its ingenuity in leveraging best practices to present unique methodologies that address complex business demands.”
          </blockquote>
          <div class="media-quote-author">— Mandvi Singh, Managing Editor, SiliconIndia</div>
        </div>

        <div class="media-quote-box" style="border-left-color: #64d8cb; margin-top: 16px;">
          <blockquote>
            “Through IndieCare AI’s platform, more than 25,000 dogs — across BMC, Panvel Municipal Corporation, corporates and educational institutions — have been digitally mapped and enrolled into the ecosystem.”
          </blockquote>
          <div class="media-quote-author">— Manohar Bidaye, Mentor & Chief Operating Officer, IndieCare AI</div>
        </div>

        <div style="display: flex; gap: 14px; flex-wrap: wrap; margin-top: 24px;">
          <a class="btn btn-primary" href="https://www.siliconindia.com/digital-magazine/ai-services-and-solutions-providers-july-2026/#page=40" target="_blank" rel="noopener">Read the Cover Story <span class="arrow">↗</span></a>
          <a class="btn btn-outline" href="#print-editions" style="border-color: #ffffff50; color: #fff;">View Print Editions</a>
        </div>
      </div>
      <div style="display: flex; flex-direction: column; gap: 20px; align-items: center; justify-content: center;">
        <img src="https://indiecare.ai/wp-content/uploads/2026/07/img_-award-certificate.png" alt="SiliconIndia AI Company of the Year 2026 Award Certificate" style="border-radius: var(--radius-md); box-shadow: 0 20px 50px rgba(0,0,0,0.5); width: 100%; max-width: 440px; height: auto;" loading="lazy">
        <span style="font-size: 12px; color: var(--mint); letter-spacing: .08em; text-transform: uppercase;">Official SiliconIndia Award Certificate</span>
      </div>
    </div>
  </div>
</section>

<!-- Why It Matters Narrative -->
<section class="section" style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container" style="max-width: 960px;">
    <div class="section-head center">
      <div class="eyebrow">WHY IT MATTERS</div>
      <h2>Safer communities. Safer strays.</h2>
      <p class="muted">Addressing a vital social challenge through structured, data-informed humane stray dog management.</p>
    </div>
    <div style="background: var(--paper); border: 1px solid var(--line); border-radius: var(--radius-md); padding: 36px 40px; font-size: 16px; line-height: 1.8; color: var(--muted);">
      <p style="margin-top: 0;">
        IndieCare AI addresses a growing social challenge by helping reduce human-animal conflict through more structured and informed stray dog management. In a space where fear, misinformation, and lack of awareness often shape public response, we work to build understanding, promote responsible action, and create safer outcomes for both communities and stray dogs.
      </p>
      <p style="margin-bottom: 0;">
        Through technology, awareness-led communication, and on-ground execution — feeding, reporting, and coordinated veterinary care — we aim to make stray dog management more humane, transparent, and auditable for municipal corporations and corporate sites across India.
      </p>
    </div>
  </div>
</section>

<!-- Official Brand & Technology Explainer Film -->
<section class="section" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container" style="max-width: 960px;">
    <div class="section-head center">
      <div class="eyebrow">OFFICIAL BRAND FILM</div>
      <h2>One Photo. Better Care.</h2>
      <p class="muted">Watch the official animated explainer showcasing how IndieCare AI connects community members, municipal bodies, and stray dogs through non-invasive digital identity.</p>
    </div>
    <div style="border-radius: var(--radius-lg); overflow: hidden; box-shadow: 0 20px 50px rgba(16,40,49,0.12); background: #000; aspect-ratio: 16/9; max-width: 860px; margin: 0 auto;">
      <video controls playsinline preload="metadata" poster="../assets/video/indiecare-hero-poster.jpg" style="width: 100%; height: 100%; object-fit: contain;">
        <source src="../assets/video/indiecare-explainer.mp4" type="video/mp4">
        Your browser does not support the video tag.
      </video>
    </div>
  </div>
</section>

<!-- In The News: Regional Press Coverage -->
<section class="section" id="news" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="section-head center">
      <div class="eyebrow">IN THE NEWS</div>
      <h2>Where We've Been Covered</h2>
      <p class="muted">Press reporting on India's first AI-assisted stray dog enumeration census in Panvel, Maharashtra.</p>
    </div>

    <div class="grid-2">
      <!-- Press Item 1: Loksatta -->
      <div class="press-card">
        <div class="press-thumb">
          <img src="https://indiecare.ai/wp-content/uploads/2026/09/Screen-Shot-2026-09-09-at-17.06.15.png" alt="Loksatta press coverage: India's first scientific stray dog survey in Panvel" loading="lazy">
        </div>
        <div class="press-body">
          <span class="card-num" style="color: var(--teal); font-weight: 700; font-size: 12px; letter-spacing: .1em;">LOKSATTA COVERAGE</span>
          <h3 style="margin: 8px 0 12px; font-size: 21px;">“India’s first scientific stray dog survey, in Panvel”</h3>
          <p style="color: var(--muted); font-size: 14.5px; line-height: 1.6; margin-bottom: 18px;">
            Maharashtra's premier daily reported on how IndieCare AI teamed with Panvel Municipal Corporation to survey every stray dog ward-by-ward using GPS motorcycle routes and digital image recognition.
          </p>
          <div style="font-size: 13px; color: var(--teal); font-weight: 700; margin-top: auto;">
            Featured in Loksatta Regional Edition · Panvel Census
          </div>
        </div>
      </div>

      <!-- Press Item 2: Lokmat -->
      <div class="press-card">
        <div class="press-thumb">
          <img src="https://indiecare.ai/wp-content/uploads/2026/08/Screen-Shot-2026-08-12-at-16.23.46.png" alt="Lokmat press coverage: Panvel's stray dogs get unique Aadhaar card" loading="lazy">
        </div>
        <div class="press-body">
          <span class="card-num" style="color: var(--teal); font-weight: 700; font-size: 12px; letter-spacing: .1em;">LOKMAT COVERAGE</span>
          <h3 style="margin: 8px 0 12px; font-size: 21px;">“Panvel’s stray dogs get a unique Aadhaar card”</h3>
          <p style="color: var(--muted); font-size: 14.5px; line-height: 1.6; margin-bottom: 18px;">
            Lokmat highlighted the rollout of Dog Aadhaar—individual digital profiles with NFC QR tags and reflective belts that allow citizens, vets, and municipal authorities to scan and verify medical records.
          </p>
          <div style="font-size: 13px; color: var(--teal); font-weight: 700; margin-top: auto;">
            Featured in Lokmat Daily · Digital Identity Milestone
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- Print Editions Gallery -->
<section class="section" id="print-editions" style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="section-head center">
      <div class="eyebrow">PRINT EDITIONS</div>
      <h2>Our Editions in Print</h2>
      <p class="muted">Full-page features, magazine spreads, and published print editions from SiliconIndia Technology.</p>
    </div>

    <div class="grid-4">
      <!-- July Edition -->
      <div class="print-edition-card">
        <div class="print-edition-thumb">
          <img src="https://indiecare.ai/wp-content/uploads/2026/10/July-scaled.png" alt="July 2026 Edition SiliconIndia" loading="lazy">
        </div>
        <div style="padding: 22px 20px; display: flex; flex-direction: column; flex: 1;">
          <span class="card-num" style="font-size: 11px; font-weight: 700; color: var(--teal); letter-spacing: .12em;">JULY 2026</span>
          <h3 style="font-size: 18px; margin: 6px 0 8px;">July Edition</h3>
          <p style="font-size: 13px; color: var(--muted); margin-bottom: 16px; line-height: 1.5;">Full-page cover story and editorial feature.</p>
          <a class="btn btn-outline" href="https://www.siliconindia.com/digital-magazine/ai-services-and-solutions-providers-july-2026/#page=40" target="_blank" rel="noopener" style="padding: 8px 14px; font-size: 12px; margin-top: auto;">Read Issue ↗</a>
        </div>
      </div>

      <!-- August Edition -->
      <div class="print-edition-card">
        <div class="print-edition-thumb">
          <img src="https://indiecare.ai/wp-content/uploads/2026/10/August.png" alt="August 2026 Edition SiliconIndia" loading="lazy">
        </div>
        <div style="padding: 22px 20px; display: flex; flex-direction: column; flex: 1;">
          <span class="card-num" style="font-size: 11px; font-weight: 700; color: var(--teal); letter-spacing: .12em;">AUGUST 2026</span>
          <h3 style="font-size: 18px; margin: 6px 0 8px;">August Edition</h3>
          <p style="font-size: 13px; color: var(--muted); margin-bottom: 16px; line-height: 1.5;">AI-Powered Platforms special spread.</p>
          <a class="btn btn-outline" href="https://www.siliconindia.com/digital-magazine/ai-powered-platforms-special-august-2026/#page=53" target="_blank" rel="noopener" style="padding: 8px 14px; font-size: 12px; margin-top: auto;">Read Issue ↗</a>
        </div>
      </div>

      <!-- September Edition -->
      <div class="print-edition-card">
        <div class="print-edition-thumb">
          <img src="https://indiecare.ai/wp-content/uploads/2026/10/September.png" alt="September 2026 Edition SiliconIndia" loading="lazy">
        </div>
        <div style="padding: 22px 20px; display: flex; flex-direction: column; flex: 1;">
          <span class="card-num" style="font-size: 11px; font-weight: 700; color: var(--teal); letter-spacing: .12em;">SEPTEMBER 2026</span>
          <h3 style="font-size: 18px; margin: 6px 0 8px;">September Edition</h3>
          <p style="font-size: 13px; color: var(--muted); margin-bottom: 16px; line-height: 1.5;">National stray animal technology impact.</p>
          <a class="btn btn-outline" href="https://www.siliconindia.com/digital-magazine/artificial-intelligence-special-september-2026/#page=2" target="_blank" rel="noopener" style="padding: 8px 14px; font-size: 12px; margin-top: auto;">Read Issue ↗</a>
        </div>
      </div>

      <!-- October Edition -->
      <div class="print-edition-card">
        <div class="print-edition-thumb">
          <img src="https://indiecare.ai/wp-content/uploads/2026/10/October-scaled.png" alt="October 2026 Edition SiliconIndia" loading="lazy">
        </div>
        <div style="padding: 22px 20px; display: flex; flex-direction: column; flex: 1;">
          <span class="card-num" style="font-size: 11px; font-weight: 700; color: var(--teal); letter-spacing: .12em;">OCTOBER 2026</span>
          <h3 style="font-size: 18px; margin: 6px 0 8px;">October Edition</h3>
          <p style="font-size: 13px; color: var(--muted); margin-bottom: 16px; line-height: 1.5;">Smart city municipal governance feature.</p>
          <a class="btn btn-outline" href="https://www.siliconindia.com/digital-magazine/october-special-2026/#page=2" target="_blank" rel="noopener" style="padding: 8px 14px; font-size: 12px; margin-top: auto;">Read Issue ↗</a>
        </div>
      </div>
    </div>

    <!-- Upcoming Edition Slot -->
    <div style="margin-top: 32px; background: var(--pale); border: 1px dashed var(--teal2); border-radius: var(--radius-md); padding: 28px 32px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 20px;">
      <div>
        <span class="stat-pill" style="margin-bottom: 8px;">SLOT RESERVED</span>
        <h4 style="margin: 0; font-size: 18px; color: var(--ink);">Upcoming Print Edition</h4>
        <p style="color: var(--muted); font-size: 14px; margin: 4px 0 0;">Artwork and digital page links will be added here as the next edition publishes.</p>
      </div>
      <a class="btn btn-outline" href="mailto:support@indiecare.ai?subject=Media%20Print%20Inquiry" style="background: var(--white);">Press Inquiries ↗</a>
    </div>
  </div>
</section>

<!-- Media & Press FAQs -->
<section class="section faq" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container faq-wrap">
    <div class="section-head center">
      <div class="eyebrow">MEDIA FAQS</div>
      <h2>Frequently Asked Questions</h2>
      <p class="muted">Information for journalists, researchers, and media professionals covering IndieCare AI.</p>
    </div>

    <details open>
      <summary>1. Is IndieCare AI featured in the media?</summary>
      <div class="answer">
        Yes. IndieCare AI has been covered by media outlets reporting on animal welfare technology and stray dog management in India, highlighting its work with NGOs, municipal bodies, and academic partners like IIT Bombay SINE, BMC SMILE Council, and IIT Guwahati.
      </div>
    </details>

    <details>
      <summary>2. What awards or recognition has IndieCare AI received?</summary>
      <div class="answer">
        IndieCare AI was named <strong>AI Company of the Year — AI-Powered Stray Animal Management Platform, 2026</strong> by SiliconIndia Magazine. It has also received formal incubation support from BMC's SMILE Council, IIT Bombay SINE, and research validation under the DBT Wellcome Trust India Alliance with IIT Guwahati.
      </div>
    </details>

    <details>
      <summary>3. Where can I find press coverage of IndieCare AI?</summary>
      <div class="answer">
        Press coverage, newspaper articles (such as Loksatta and Lokmat), and SiliconIndia print editions are listed directly on this Media page, along with links to the original digital publications.
      </div>
    </details>

    <details>
      <summary>4. How can journalists contact IndieCare AI for a story?</summary>
      <div class="answer">
        Journalists can reach the IndieCare AI communications team directly by emailing <strong>support@indiecare.ai</strong> with "Media Inquiry" in the subject line or by calling <strong>+91 90048 43851</strong> to request interviews, high-resolution imagery, or executive comments.
      </div>
    </details>

    <details>
      <summary>5. Does IndieCare AI provide data or statistics for media use?</summary>
      <div class="answer">
        Yes. IndieCare AI can provide anonymized enumeration, vaccination, and sterilization data for journalists and academic researchers covering stray dog welfare in India, subject to partner NGO and municipal data-sharing guidelines.
      </div>
    </details>

    <details>
      <summary>6. What topics does IndieCare AI's media coverage usually focus on?</summary>
      <div class="answer">
        Media coverage focuses on One Health, AI computer vision for non-invasive dog identification, municipal population control under the Animal Birth Control (ABC) Rules 2023, anti-rabies vaccination herd immunity, and resolving human–canine conflict in urban centers.
      </div>
    </details>
  </div>
</section>

<!-- Media & Press Enquiries -->
<section class="section" style="background: var(--white);">
  <div class="container" style="max-width: 960px;">
    <div class="media-enquiry-card">
      <div>
        <div class="eyebrow">MEDIA & PRESS</div>
        <h3 style="font-size: 26px; margin-bottom: 12px;">Press Enquiries & Media Kit</h3>
        <p style="color: var(--muted); font-size: 15px; line-height: 1.65; margin-bottom: 20px;">
          Writing an editorial or covering smart city animal welfare? Connect directly with our media relations desk for founder quotes, field survey data, or high-res brand photography.
        </p>
        <div style="font-size: 14.5px; color: var(--ink); line-height: 1.8;">
          <p style="margin: 0;"><strong>Press Contact:</strong> <a href="mailto:support@indiecare.ai?subject=Press%20Inquiry" style="color: var(--teal); font-weight: 700;">support@indiecare.ai</a></p>
          <p style="margin: 0;"><strong>Media Phone:</strong> <a href="tel:+919004843851" style="color: var(--teal); font-weight: 700;">+91 90048 43851</a></p>
          <p style="margin: 0; color: var(--muted); font-size: 13px;">Mon–Fri, 9:00AM – 6:00PM IST</p>
        </div>
      </div>
      <div>
        <form class="contact-form" id="media-callback-form">
          <h3 style="font-size: 24px; margin-bottom: 6px;">Request Press Briefing</h3>
          <p class="sub" style="margin-bottom: 18px;">Direct Media Relations Desk</p>
          <input name="name" required placeholder="Your name or publication" aria-label="Name or Publication">
          <input name="email" required type="email" placeholder="Work email address" aria-label="Email">
          <input name="phone" required type="tel" placeholder="Phone number" aria-label="Phone number">
          <button type="submit">Submit Media Request →</button>
          <p class="form-status" role="status" aria-live="polite"></p>
        </form>
      </div>
    </div>
  </div>
</section>

{footer}
'''

    with open('media/index.html', 'w') as f:
        f.write(head + body)
    print("Built media/index.html")

# =========================================================================
# BUILD STRAY DOG BLOG HUB (stray-dog-blog/index.html)
# =========================================================================
def build_blog_hub():
    ensure_dir('stray-dog-blog')
    head = get_head(
        title="Stray Dog Blog — Insights & Research on Canine Welfare",
        description="Articles, research, and legal guides on stray dog management, One Health, rabies eradication, responsible feeding, and canine behavior.",
        canonical_url="https://indiecare.ai/stray-dog-blog/",
        depth=1
    )
    header = get_header(active_nav="blogs", depth=1)
    footer = get_footer(depth=1)

    cards_html = []
    for p in all_posts:
        title = p['title']['rendered']
        slug = p['slug']
        cat = get_cat(p)
        date_str = format_date(p.get('date'))
        excerpt = strip_tags(p.get('excerpt', {}).get('rendered', ''))[:160] + "..."
        # Default placeholder thumbnail if no media
        img = "https://indiecare.ai/wp-content/uploads/2026/02/WhatsApp-Image-2026-02-07-at-9.07.36-AM-2-700x700.jpeg"
        
        cards_html.append(f'''
      <a class="post-card" href="../{slug}/" data-category="{cat}" style="text-decoration: none; color: inherit; display: flex; flex-direction: column;">
        <div class="post-thumb">
          <img src="{img}" alt="{title}" loading="lazy">
        </div>
        <div class="post-body">
          <div class="post-meta">
            <span class="post-category">{cat}</span>
            <span>{date_str}</span>
          </div>
          <h3>{title}</h3>
          <p>{excerpt}</p>
          <span class="read-link">Read Article <span>→</span></span>
        </div>
      </a>
''')

    cards_joined = '\n'.join(cards_html)

    body = f'''
{header}

<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../">Home</a>
      <span class="sep">/</span>
      <span class="current">Stray Dog Blog</span>
    </nav>
    <div class="page-hero-single">
      <div class="eyebrow">EDITORIAL MAGAZINE</div>
      <h1>Insights, Research & Legal Guides for Stray Dog Welfare.</h1>
      <p class="lead">
        Evidence-based articles on canine behavior, community feeding ethics, municipal birth control regulations, and One Health technology.
      </p>
    </div>
  </div>
</section>

<section class="section" style="background: var(--paper);">
  <div class="container">
    <!-- Category Filter Bar -->
    <div class="blog-filter-bar">
      <button class="filter-btn active" data-filter="all">All Articles ({len(all_posts)})</button>
      <button class="filter-btn" data-filter="Animal Welfare">Animal Welfare</button>
      <button class="filter-btn" data-filter="Dealing With Stray Dogs">Dealing With Strays</button>
      <button class="filter-btn" data-filter="Stray Dogs & Society">Stray Dogs & Society</button>
      <button class="filter-btn" data-filter="Regulations">Regulations & ABC Rules</button>
      <button class="filter-btn" data-filter="Stray Dog Technology">Technology</button>
      <button class="filter-btn" data-filter="Newsletter">Newsletters</button>
    </div>

    <div class="grid-3" id="blog-grid">
      {cards_joined}
    </div>
  </div>
</section>

{footer}
'''

    with open('stray-dog-blog/index.html', 'w') as f:
        f.write(head + body)
    print("Built stray-dog-blog/index.html")

# =========================================================================
# BUILD NEWSLETTERS PAGE (newsletters/index.html)
# =========================================================================
def build_newsletters():
    ensure_dir('newsletters')
    head = get_head(
        title="Newsletters Archive — Community Updates & Stories",
        description="Explore published editions of the IndieCare AI community newsletter on dog feeding, injury prevention, rabies elimination, and urban coexistence.",
        canonical_url="https://indiecare.ai/newsletters/",
        depth=1
    )
    header = get_header(active_nav="newsletters", depth=1)
    footer = get_footer(depth=1)

    newsletter_issues = [
        {
            "title": "That limping dog you saw yesterday. It's still waiting for help",
            "date": "July 2026",
            "slug": "that-limping-dog-you-saw-yesterday-its-still-waiting-for-help",
            "desc": "How swift citizen reporting through IndieCare AI connects injured street animals with emergency veterinary rescue."
        },
        {
            "title": "Why Choosing the Right Food for Strays is Important",
            "date": "July 2026",
            "slug": "why-choosing-the-right-food-for-strays-is-important",
            "desc": "A nutritional and behavioral guide to feeding street dogs responsibly without triggering food aggression or sanitation issues."
        },
        {
            "title": "Stray Dogs & Road Accidents. What’s the Solution?",
            "date": "July 2026",
            "slug": "stray-dogs-road-accidents-whats-the-solution",
            "desc": "Examining night vehicular collisions and how reflective Dog Aadhaar collar belts prevent deadly accidents on roads."
        },
        {
            "title": "Help Injured Stray Dogs with Just One Click",
            "date": "July 2026",
            "slug": "help-injured-stray-dogs-with-just-one-click",
            "desc": "One-touch QR reporting enables municipal workers, security guards, and citizens to alert local veterinary dispensaries."
        },
        {
            "title": "Summer is Here—And Stray Dogs Are Suffering",
            "date": "July 2026",
            "slug": "summer-is-here-and-stray-dogs-are-suffering",
            "desc": "Heatstroke prevention, clean water station mapping, and dehydration awareness for neighborhood stray packs."
        },
        {
            "title": "Be a Street Dog Guardian",
            "date": "July 2026",
            "slug": "be-a-street-dog-guardian",
            "desc": "How individual citizens can register as certified caregivers to protect community dogs and resolve RWA tensions."
        }
    ]

    cards_html = []
    for issue in newsletter_issues:
        cards_html.append(f'''
      <a class="newsletter-card" href="../{issue['slug']}/" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; justify-content: space-between;">
        <div>
          <span class="card-num" style="font-size: 11px; font-weight: 700; color: var(--teal); letter-spacing: .12em; text-transform: uppercase; margin-bottom: 8px; display: block;">{issue['date']} · OFFICIAL ISSUE</span>
          <h3 style="font-size: 20px; line-height: 1.35; margin-bottom: 12px;">{issue['title']}</h3>
          <p style="color: var(--muted); font-size: 14.5px; line-height: 1.6; margin-bottom: 20px;">{issue['desc']}</p>
        </div>
        <div style="margin-top: auto; padding-top: 16px; border-top: 1px solid var(--line); display: flex; align-items: center; justify-content: space-between;">
          <span style="color: var(--teal); font-weight: 700; font-size: 13.5px; display: inline-flex; align-items: center; gap: 6px;">Read Complete Issue <span class="arrow">→</span></span>
          <span style="font-size: 11px; font-weight: 700; background: var(--pale); color: var(--teal); padding: 4px 10px; border-radius: 99px;">Verified Web Edition</span>
        </div>
      </a>
''')

    cards_joined = '\n'.join(cards_html)

    body = f'''
{header}

<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../">Home</a>
      <span class="sep">/</span>
      <span class="current">Newsletters</span>
    </nav>
    <div class="page-hero-single">
      <div class="eyebrow">COMMUNITY PUBLICATIONS</div>
      <h1>IndieCare AI Newsletters Archive.</h1>
      <p class="lead">
        Monthly publications dedicated to responsible stray care, street dog safety, municipal birth control updates, and humane coexistence.
      </p>
    </div>
  </div>
</section>

<!-- Newsletter Archive Grid -->
<section class="section" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="grid-3">
      {cards_joined}
    </div>
  </div>
</section>

<!-- Newsletter Sign Up -->
<section class="section" style="background: var(--white);">
  <div class="container" style="max-width: 760px; text-align: center;">
    <div class="eyebrow" style="justify-content: center;">STAY INFORMED</div>
    <h2>Subscribe to the IndieCare Newsletter</h2>
    <p class="muted" style="margin-bottom: 32px;">Get practical animal care guides, legal updates, and research highlights delivered directly to your inbox.</p>
    <form class="newsletter-form" style="display: flex; gap: 12px; max-width: 500px; margin: auto;">
      <input type="email" required placeholder="Enter your email address" aria-label="Email" style="flex: 1; border: 1px solid var(--line); border-radius: 99px; padding: 14px 20px; font-size: 14px;">
      <button type="submit" style="white-space: nowrap; border-radius: 99px; background: var(--mint); color: #123b35; font-weight: 700; padding: 14px 28px; border: 0; cursor: pointer; transition: transform .2s, background .2s;">Subscribe</button>
    </form>
  </div>
</section>

{footer}
'''

    with open('newsletters/index.html', 'w') as f:
        f.write(head + body)
    print("Built newsletters/index.html")

# =========================================================================
# BUILD INDIVIDUAL BLOG ARTICLES (Reusable Detail Template for all 27 posts)
# =========================================================================
def build_blog_articles():
    for p in all_posts:
        slug = p['slug']
        ensure_dir(slug)
        title = p['title']['rendered']
        cat = get_cat(p)
        date_str = format_date(p.get('date'))
        raw_content = p.get('content', {}).get('rendered', '')
        clean_content = clean_elementor_html(raw_content)

        # Extract headings for Table of Contents
        headings = re.findall(r'<h[23][^>]*>(.*?)</h[23]>', clean_content, re.I)
        toc_items = []
        for i, h in enumerate(headings[:8]):
            clean_h = strip_tags(h)
            if clean_h and len(clean_h) > 3:
                h_id = f"heading-{i}"
                # inject id into content
                clean_content = clean_content.replace(h, f'<span id="{h_id}"></span>{h}', 1)
                toc_items.append(f'<li><a href="#{h_id}">{clean_h}</a></li>')

        toc_html = f'''
      <aside class="article-toc">
        <h4>Table of Contents</h4>
        <ul>
          {''.join(toc_items)}
        </ul>
      </aside>
''' if toc_items else '<aside class="article-toc" style="display:none;"></aside>'

        head = get_head(
            title=f"{title}",
            description=strip_tags(p.get('excerpt', {}).get('rendered', ''))[:160],
            canonical_url=f"https://indiecare.ai/{slug}/",
            depth=1
        )
        header = get_header(active_nav="blogs", depth=1)
        footer = get_footer(depth=1)

        # Related articles
        related = [other for other in all_posts if other['slug'] != slug][:3]
        related_cards = []
        for rel in related:
            related_cards.append(f'''
        <div class="post-card">
          <div class="post-body">
            <span class="post-category">{get_cat(rel)}</span>
            <h3 style="font-size: 17px;"><a href="../{rel['slug']}/">{rel['title']['rendered']}</a></h3>
            <a class="read-link" href="../{rel['slug']}/">Read Article <span>→</span></a>
          </div>
        </div>
''')
        related_joined = '\n'.join(related_cards)

        body = f'''
<div class="article-reading-progress" id="reading-progress"></div>

{header}

<header class="article-header">
  <div class="container article-header-wrap">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../">Home</a>
      <span class="sep">/</span>
      <a href="../stray-dog-blog/">Blog</a>
      <span class="sep">/</span>
      <span class="current">{cat}</span>
    </nav>
    <div class="eyebrow">{cat}</div>
    <h1 class="article-title">{title}</h1>
    <div class="article-meta">
      <span>Published: <strong>{date_str}</strong></span>
      <span>·</span>
      <span>Estimated Reading Time: <strong>5 min</strong></span>
      <span>·</span>
      <span>Author: <strong>IndieCare AI Editorial Team</strong></span>
    </div>
  </div>
</header>

<div class="container">
  <div class="article-featured-img">
    <img src="https://indiecare.ai/wp-content/uploads/2026/02/WhatsApp-Image-2026-02-07-at-9.07.36-AM-2-700x700.jpeg" alt="{title}">
  </div>

  <div class="article-body-grid">
    {toc_html}
    <main class="article-prose" style="max-width: 740px;">
      {clean_content}

      <div class="callout" style="margin-top: 48px;">
        <h4>How IndieCare.ai Can Help</h4>
        <p style="margin: 0; font-size: 14.5px; color: var(--muted); line-height: 1.65;">
          Feeding, vaccinating, and managing strays the right way ensures their health and community safety. Use IndieCare.ai to check a stray dog’s health, report emergencies, and verify vaccination status.
        </p>
      </div>
    </main>
  </div>
</div>

<!-- Related Articles Section -->
<section class="section" style="background: var(--paper); margin-top: 64px; border-top: 1px solid var(--line);">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">CONTINUE READING</div>
      <h2>Related Articles & Research</h2>
    </div>
    <div class="grid-3">
      {related_joined}
    </div>
  </div>
</section>

{footer}
'''

        with open(f"{slug}/index.html", 'w') as f:
            f.write(head + body)
    print(f"Built all {len(all_posts)} blog article detail pages.")

# Supporting policy pages
def build_policy_pages():
    for pol_slug, pol_title in [
        ('privacy-policy', 'Privacy Policy'),
        ('terms-and-conditions', 'Terms and Conditions'),
        ('contact-us', 'Contact Us')
    ]:
        ensure_dir(pol_slug)
        head = get_head(
            title=f"{pol_title} — IndieCare AI",
            description=f"Official {pol_title} for IndieCare AI Solutions Private Limited.",
            canonical_url=f"https://indiecare.ai/{pol_slug}/",
            depth=1
        )
        header = get_header(depth=1)
        footer = get_footer(depth=1)

        body = f'''
{header}
<section class="page-hero compact">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../">Home</a>
      <span class="sep">/</span>
      <span class="current">{pol_title}</span>
    </nav>
    <div class="page-hero-single">
      <h1>{pol_title}</h1>
      <p class="lead">IndieCare AI Solutions Private Limited</p>
    </div>
  </div>
</section>
<section class="section" style="background: var(--white);">
  <div class="container article-prose" style="max-width: 820px;">
    <h2>1. General Information</h2>
    <p>IndieCare AI Solutions Private Limited operates the website and mobile applications at indiecare.ai. We are committed to maintaining data privacy, scientific integrity, and compliance with the Animal Birth Control Rules 2023, Prevention of Cruelty to Animals Act 1960, and relevant Indian IT and digital personal data protection frameworks.</p>
    <h2>2. Inquiries and Contact</h2>
    <p>For inquiries, support, or data privacy requests:</p>
    <p><strong>Address:</strong> 1902, A Wing, Oberoi Gardens, Thakur Village, Kandivali (E), Mumbai 400101, Maharashtra, India.<br>
    <strong>Phone:</strong> +91 90048 43851<br>
    <strong>Email:</strong> support@indiecare.ai</p>
  </div>
</section>
{footer}
'''
        with open(f"{pol_slug}/index.html", 'w') as f:
            f.write(head + body)
        print(f"Built policy page: {pol_slug}/index.html")

print("Remaining pages builder ready.")
