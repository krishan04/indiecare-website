import re

with open('build_site_pages.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Replace external WP team images with local assets
code = code.replace('https://indiecare.ai/wp-content/uploads/elementor/thumbs/photo_-Manohar-Bidaye-rse0s0w4mdkgbc6p4u388g4w1feko19hubwic50yq8.png', '../assets/img/team-manohar.png')
code = code.replace('https://indiecare.ai/wp-content/uploads/elementor/thumbs/Frame-1707479443-1-rpri1zvwpt03jtemkw0jcwcy86lbu1l0xdvlq82nrk.png', '../assets/img/team-sudhan.png')
code = code.replace('https://indiecare.ai/wp-content/uploads/elementor/thumbs/photo_-Madhura-Bidaye-rse0s1tyt7lqmy5bzchusxwcmt9xvqd86gjztezkk0.png', '../assets/img/team-madhura.png')
code = code.replace('https://indiecare.ai/wp-content/uploads/elementor/thumbs/Frame-1707479443-2-rpri5vxv04btlpr6v2jy6f0mqlf0oy114n2y8gb00g.png', '../assets/img/team-deepak.png')
code = code.replace('https://indiecare.ai/wp-content/uploads/elementor/thumbs/Frame-1707479443-3-rpri7ap5969b0npgmohsx27itegu8lmjbmb65e7qog.png', '../assets/img/team-chaitra.png')
code = code.replace('https://indiecare.ai/wp-content/uploads/elementor/thumbs/photo_-Kunjan-Trivedi-rse0s3pn6voba62lodb3xxf9tl0ob4koupuyryws7k.png', '../assets/img/team-kunjan.png')

# 2. Define the 3 extended sections
extended_sections = '''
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
'''

marker = '<!-- Dialog Modals for Team Bios'
if marker in code:
    code = code.replace(marker, extended_sections + '\n' + marker)
    with open('build_site_pages.py', 'w', encoding='utf-8') as f:
        f.write(code)
    print('Successfully inserted extended sections into build_site_pages.py!')
else:
    print('Marker not found in build_site_pages.py!')
