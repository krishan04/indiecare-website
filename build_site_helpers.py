import os
import json
import re
from html.parser import HTMLParser

# Helper to ensure directory exists
def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

# Clean text from HTML
def strip_tags(html):
    class MLStripper(HTMLParser):
        def __init__(self):
            super().__init__()
            self.reset()
            self.strict = False
            self.convert_charrefs = True
            self.text = []
        def handle_data(self, d):
            self.text.append(d)
        def get_data(self):
            return ''.join(self.text)
    s = MLStripper()
    s.feed(html or '')
    return s.get_data().strip()

def clean_elementor_html(html_str):
    if not html_str:
        return ""
    # Fix broken legacy URL typos from source CMS
    cleaned = html_str.replace('href="tps://', 'href="https://').replace("href='tps://", "href='https://")
    # Remove Elementor script tags, widget styles, and internal JSON
    cleaned = re.sub(r'<script[\s\S]*?</script>', '', cleaned, flags=re.I)
    cleaned = re.sub(r'<style[\s\S]*?</style>', '', cleaned, flags=re.I)
    # Convert any <h1> in article body to <h2> to maintain strict single-H1 hierarchy
    cleaned = re.sub(r'<h1\b([^>]*)>', r'<h2\1>', cleaned, flags=re.I)
    cleaned = re.sub(r'</h1>', r'</h2>', cleaned, flags=re.I)
    
    # Ensure every img tag has a non-empty alt attribute
    def fix_img_alt(match):
        img_tag = match.group(0)
        if 'alt=' not in img_tag or re.search(r'alt=[\"\']\s*[\"\']', img_tag):
            img_tag = re.sub(r'alt=[\"\']\s*[\"\']', '', img_tag)
            if img_tag.endswith('/>'):
                img_tag = img_tag[:-2].rstrip() + ' alt="IndieCare AI stray animal welfare documentation" />'
            elif img_tag.endswith('>'):
                img_tag = img_tag[:-1].rstrip() + ' alt="IndieCare AI stray animal welfare documentation">'
        return img_tag
    cleaned = re.sub(r'<img\b[^>]*>', fix_img_alt, cleaned, flags=re.I)
    return cleaned


# Base layout components
def get_head(title, description, canonical_url, depth=0):
    rel_prefix = '../' * depth
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#000000">
<title>{title} — IndieCare AI</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical_url}">
<!-- Favicon & Touch Icons -->
<link rel="icon" type="image/png" sizes="32x32" href="{rel_prefix}assets/img/favicon-32x32.png?v=5">
<link rel="icon" type="image/png" sizes="16x16" href="{rel_prefix}assets/img/favicon-16x16.png?v=5">
<link rel="icon" type="image/svg+xml" href="{rel_prefix}favicon.svg?v=5">
<link rel="apple-touch-icon" sizes="180x180" href="{rel_prefix}assets/img/apple-touch-icon.png?v=5">
<link rel="shortcut icon" href="{rel_prefix}favicon.ico?v=5">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel_prefix}css/indiecare-theme.css">
<!-- Open Graph -->
<meta property="og:title" content="{title} — IndieCare AI">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical_url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="IndieCare AI">
<meta property="og:image" content="https://indiecare.ai/wp-content/uploads/2024/06/cropped-cropped-cropped-IndieCare_AI_Logo_500.png">
</head>
<body id="top">
'''

def get_header(active_nav="", depth=0):
    rel_prefix = '../' * depth
    home_url = '../' * depth if depth > 0 else './'
    
    act_about = ' active' if active_nav == 'about' else ''
    act_services = ' active' if active_nav == 'services' else ''
    act_stakeholders = ' active' if active_nav == 'stakeholders' else ''
    act_projects = ' active' if active_nav == 'projects' else ''
    act_media = ' active' if active_nav == 'media' else ''
    act_careers = ' active' if active_nav == 'careers' else ''
    act_blogs = ' active' if active_nav == 'blogs' else ''
    act_newsletters = ' active' if active_nav == 'newsletters' else ''
    
    return f'''
<div class="announcement">
  <div class="container announcement-inner">
    <span class="announcement-pill">Adoption Drive</span>
    <span class="announcement-text">Give an Indie a Forever Home.</span>
    <a href="{rel_prefix}stray-adoption/" class="announcement-link">Explore Adoption <span class="arrow">→</span></a>
  </div>
</div>

<header class="header" id="site-header">
  <div class="container nav">
    <a class="brand" href="{home_url}" aria-label="IndieCare AI home">
      <img src="{rel_prefix}assets/indiecare-logo-horizontal.png" alt="IndieCare AI" width="156" height="42">
    </a>
    
    <button class="menu-toggle" id="menu-toggle" aria-label="Toggle navigation" aria-expanded="false">
      <span class="hamburger-box">
        <span class="hamburger-inner"></span>
      </span>
    </button>
    
    <nav class="navlinks" id="main-nav" aria-label="Main navigation">
      <div class="nav-item">
        <a href="{rel_prefix}about-us/" class="nav-link{act_about}">About</a>
      </div>
      
      <div class="nav-item has-dropdown">
        <a href="{rel_prefix}all-services/" class="nav-link{act_services}" aria-haspopup="true">Solutions <span class="nav-caret">▾</span></a>
        <div class="dropdown-menu dropdown-solutions">
          <div class="dropdown-cols">
            <div class="dropdown-col">
              <span class="dropdown-heading">Core Scientific Programs</span>
              <a href="{rel_prefix}stray-enumeration/" class="dropdown-item">
                <span class="dropdown-icon">📊</span>
                <span class="dropdown-info">
                  <strong>Scientific Enumeration</strong>
                  <small>AI motorcycle survey & census</small>
                </span>
              </a>
              <a href="{rel_prefix}tagging-and-digital-profiling/" class="dropdown-item">
                <span class="dropdown-icon">🏷️</span>
                <span class="dropdown-info">
                  <strong>Dog Aadhaar Profiling</strong>
                  <small>AI facial biometric tracking</small>
                </span>
              </a>
              <a href="{rel_prefix}veterinary-care-for-stray/" class="dropdown-item">
                <span class="dropdown-icon">🩺</span>
                <span class="dropdown-info">
                  <strong>Veterinary Care</strong>
                  <small>Sterilization & clinic logistics</small>
                </span>
              </a>
              <a href="{rel_prefix}stray-vaccination/" class="dropdown-item">
                <span class="dropdown-icon">💉</span>
                <span class="dropdown-info">
                  <strong>Stray Vaccination</strong>
                  <small>Anti-rabies cold chain protocols</small>
                </span>
              </a>
              <a href="{rel_prefix}stray-dog-incident-reporting/" class="dropdown-item">
                <span class="dropdown-icon">🚨</span>
                <span class="dropdown-info">
                  <strong>Incident Reporting</strong>
                  <small>Dog bite triage & rapid alerts</small>
                </span>
              </a>
            </div>
            
            <div class="dropdown-col">
              <span class="dropdown-heading">Community & Welfare</span>
              <a href="{rel_prefix}stray-dog-caregiver-program/" class="dropdown-item">
                <span class="dropdown-icon">🤝</span>
                <span class="dropdown-info">
                  <strong>Caregivers Program</strong>
                  <small>Feeding routes & daily management</small>
                </span>
              </a>
              <a href="{rel_prefix}stray-adoption/" class="dropdown-item">
                <span class="dropdown-icon">🏠</span>
                <span class="dropdown-info">
                  <strong>Stray Adoption</strong>
                  <small>Forever home onboarding</small>
                </span>
              </a>
              <a href="{rel_prefix}stray-fostering/" class="dropdown-item">
                <span class="dropdown-icon">🐕</span>
                <span class="dropdown-info">
                  <strong>Stray Fostering</strong>
                  <small>Post-op temporary foster care</small>
                </span>
              </a>
              <a href="{rel_prefix}community-outreach/" class="dropdown-item">
                <span class="dropdown-icon">🌐</span>
                <span class="dropdown-info">
                  <strong>Community Outreach</strong>
                  <small>Conflict mitigation workshops</small>
                </span>
              </a>
              <a href="{rel_prefix}ngo-partnerships-for-stray-dog-welfare/" class="dropdown-item">
                <span class="dropdown-icon">🐾</span>
                <span class="dropdown-info">
                  <strong>NGO Partnerships</strong>
                  <small>Collaborative shelter framework</small>
                </span>
              </a>
            </div>
          </div>
          <div class="dropdown-footer">
            <a href="{rel_prefix}all-services/">View All 10 Municipal Solutions →</a>
          </div>
        </div>
      </div>
      
      <div class="nav-item has-dropdown">
        <a href="{rel_prefix}stakeholders/" class="nav-link{act_stakeholders}" aria-haspopup="true">Stakeholders <span class="nav-caret">▾</span></a>
        <div class="dropdown-menu dropdown-stakeholders">
          <div class="dropdown-col">
            <a href="{rel_prefix}governments-corporations/" class="dropdown-item">
              <span class="dropdown-icon">🏛️</span>
              <span class="dropdown-info">
                <strong>Governments & Corporations</strong>
                <small>Municipal corporations & local bodies</small>
              </span>
            </a>
            <a href="{rel_prefix}corporates-industries-campuses/" class="dropdown-item">
              <span class="dropdown-icon">🏢</span>
              <span class="dropdown-info">
                <strong>Corporates & Campuses</strong>
                <small>Refineries, PSUs & universities</small>
              </span>
            </a>
            <a href="{rel_prefix}ngos-dog-shelters/" class="dropdown-item">
              <span class="dropdown-icon">🏥</span>
              <span class="dropdown-info">
                <strong>NGOs & Shelters</strong>
                <small>Animal welfare organisations</small>
              </span>
            </a>
            <a href="{rel_prefix}animal-caregivers/" class="dropdown-item">
              <span class="dropdown-icon">🐕</span>
              <span class="dropdown-info">
                <strong>Animal Caregivers</strong>
                <small>Street dog guardians & feeders</small>
              </span>
            </a>
            <a href="{rel_prefix}veterinary/" class="dropdown-item">
              <span class="dropdown-icon">🩺</span>
              <span class="dropdown-info">
                <strong>Veterinary Practitioners</strong>
                <small>Clinics & mobile veterinary units</small>
              </span>
            </a>
          </div>
          <div class="dropdown-footer">
            <a href="{rel_prefix}stakeholders/">Explore All Stakeholder Frameworks →</a>
          </div>
        </div>
      </div>
      
      <div class="nav-item">
        <a href="{rel_prefix}projects/" class="nav-link{act_projects}">Projects</a>
      </div>
      
      <div class="nav-item">
        <a href="{rel_prefix}media/" class="nav-link{act_media}">Media</a>
      </div>
      
      <div class="nav-item">
        <a href="{rel_prefix}careers/" class="nav-link{act_careers}">Careers <span class="nav-hiring-badge">Hiring</span></a>
      </div>
      
      <div class="nav-item">
        <a href="{rel_prefix}stray-dog-blog/" class="nav-link{act_blogs}">Blogs</a>
      </div>

      <div class="nav-item nav-cta-wrap">
        <a class="btn btn-nav-cta" href="{home_url}#contact">Contact Us <span class="arrow">→</span></a>
      </div>
      
      <div class="mobile-drawer-contact">
        <p class="drawer-contact-title">Field Operations Helpline</p>
        <a href="tel:+919004843851" class="drawer-contact-link">📞 +91 90048 43851</a>
        <a href="mailto:support@indiecare.ai" class="drawer-contact-link">✉ support@indiecare.ai</a>
      </div>
    </nav>
  </div>
</header>
'''

def get_footer(depth=0):
    rel_prefix = '../' * depth
    home_url = '../' * depth if depth > 0 else './'
    return f'''
<footer class="footer" id="contact">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="{home_url}" aria-label="IndieCare AI">
          <img src="{rel_prefix}assets/indiecare-logo-horizontal.png" alt="IndieCare AI" width="160" height="45" style="max-width: 170px; height: auto;">
        </a>
        <p class="muted" style="margin-top: 18px; color: #a1b5b0; font-size: 14.5px; line-height: 1.65;">
          IndieCare AI helps cities, institutions, and large industrial sites manage stray dogs scientifically with compassion, powered by AI, Machine Learning, and on-ground One Health frameworks.
        </p>
        <div style="margin-top: 22px;">
          <p style="font-size: 13px; font-weight: 700; color: #eaf7f0; text-transform: uppercase; letter-spacing: .08em; margin-bottom: 8px;">Institutional Support</p>
          <p style="font-size: 13px; color: #a1b5b0; line-height: 1.6;">
            Incubated by SMILE Council of BMC and SINE at IIT Bombay.<br>Technology validated by IIT Guwahati.
          </p>
        </div>
      </div>

      <div class="footer-col">
        <h4>Solutions</h4>
        <a href="{rel_prefix}stray-enumeration/">Scientific Enumeration</a>
        <a href="{rel_prefix}tagging-and-digital-profiling/">Dog Aadhaar Profiling</a>
        <a href="{rel_prefix}veterinary-care-for-stray/">Veterinary Care</a>
        <a href="{rel_prefix}stray-vaccination/">Stray Vaccination</a>
        <a href="{rel_prefix}stray-dog-caregiver-program/">Caregivers Program</a>
        <a href="{rel_prefix}stray-adoption/">Stray Adoption</a>
        <a href="{rel_prefix}stray-fostering/">Stray Fostering</a>
        <a href="{rel_prefix}stray-dog-incident-reporting/">Incident Reporting</a>
      </div>

      <div class="footer-col">
        <h4>Stakeholders</h4>
        <a href="{rel_prefix}governments-corporations/">Governments & Corporations</a>
        <a href="{rel_prefix}corporates-industries-campuses/">Corporates & Campuses</a>
        <a href="{rel_prefix}ngos-dog-shelters/">NGOs & Shelters</a>
        <a href="{rel_prefix}animal-caregivers/">Animal Caregivers</a>
        <a href="{rel_prefix}veterinary/">Veterinary Practitioners</a>
      </div>

      <div class="footer-col">
        <h4>Company & Connect</h4>
        <a href="{rel_prefix}about-us/">About IndieCare</a>
        <a href="{rel_prefix}careers/">Careers <span style="background: var(--teal); color: #fff; font-size: 10px; padding: 2px 7px; border-radius: 99px; font-weight: 700;">Hiring</span></a>
        <a href="{rel_prefix}projects/">Projects & Case Studies</a>
        <a href="{rel_prefix}media/">Media Coverage</a>
        <a href="{rel_prefix}stray-dog-blog/">Stray Dog Blog</a>
        <a href="{rel_prefix}newsletters/">Newsletters Archive</a>
        <div style="margin-top: 16px; font-size: 13px; color: #a1b5b0;">
          <p style="margin: 0 0 4px;"><strong>Location:</strong> Mumbai, Maharashtra</p>
          <p style="margin: 0 0 4px;"><strong>Email:</strong> <a href="mailto:support@indiecare.ai" style="color: #b0eadd;">support@indiecare.ai</a></p>
          <p style="margin: 0;"><strong>Phone:</strong> <a href="tel:+919004843851" style="color: #b0eadd;">+91 90048 43851</a></p>
        </div>
      </div>
    </div>

    <div class="footer-bottom">
      <div>© 2026 IndieCare AI Solutions Private Limited. All rights reserved.</div>
      <div style="display: flex; gap: 20px;">
        <a href="{rel_prefix}privacy-policy/" style="color: #a1b5b0;">Privacy Policy</a>
        <a href="{rel_prefix}terms-and-conditions/" style="color: #a1b5b0;">Terms & Conditions</a>
      </div>
    </div>
  </div>
</footer>

<script src="{rel_prefix}js/indiecare-core.js"></script>
</body>
</html>
'''

print("Core generator helper modules compiled successfully.")
