import os
import json
from build_site_helpers import get_head, get_header, get_footer, ensure_dir

# List of 11 Services with verified details
services_catalog = [
    {
        "slug": "stray-enumeration",
        "aliases": ["stray-enumeration"],
        "num": "01",
        "title": "Scientific Enumeration / Survey",
        "tagline": "Scientific enumeration of free-roaming dogs",
        "summary": "IndieCare AI supports Local Bodies and large sites with scientific enumeration to map free-roaming dog populations on-ground.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/Scientific-Enumeration-Survey-1.jpg",
        "description": "IndieCare AI supports Local Bodies, municipal corporations, and large industrial sites with scientific enumeration to map free-roaming dog populations on-ground. This baseline census helps plan vaccination and sterilization coverage, identify risk zones, and track progress over time through an organized, One Health–aligned database.",
        "steps": [
            ("Route Mapping & Route Navigation", "Survey routes are predetermined across city wards, high-density zones (fish markets, crematoriums, stations), and industrial boundaries, traversed at consistent speeds (~20 km/h) during peak activity hours."),
            ("Real-Time Mobile App Logging", "Equipped with the IndieCare AI Mobile App, field researchers capture photo records, physical attributes (age, gender, size, coat color), trap-shy/trap-eager behavioral traits, and precise GPS geolocation."),
            ("AI-Assisted De-duplication", "Computer vision algorithms process incoming dog photos to avoid double-counting free-roaming animals across adjacent survey sectors."),
            ("Auditable Population Registry", "Municipal commissioners and site heads receive ward-wise, zone-wise demographic reports directly aligned with Animal Birth Control Rules 2023.")
        ],
        "benefits": [
            "Baseline data eliminates guesswork in ABC/ARV budget planning",
            "Identifies high-density bite-risk and unsterilized clusters",
            "Full compliance with NAPRE (National Action Plan for Dog-Mediated Rabies Elimination)",
            "Proven at scale in Panvel Municipal Corporation (25,000+ dogs mapped)"
        ],
        "faqs": [
            ("How does IndieCare avoid counting the same dog twice?", "By using GPS-tagged routes, timestamped photo logging, and computer vision facial and descriptor matching to detect duplicate encounters."),
            ("Are pet dogs included in the survey?", "No. Only free-roaming stray community dogs are mapped and catalogued; household pet dogs are excluded."),
            ("Who conducts the field surveys?", "Trained field enumerators supervised by veterinary coordinators and operations leads using standardized protocols.")
        ]
    },
    {
        "slug": "tagging-and-digital-profiling",
        "aliases": ["tagging-and-digital-profiling"],
        "num": "02",
        "title": "Tagging and Digital Profiling",
        "tagline": "Dog Aadhaar: A unique digital identity for every stray dog",
        "summary": "IndieCare AI enables tagging and digital profiling through Dog Aadhaar ID so every dog can be identified individually.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/Tagging-and-Digital-Profiling.jpg",
        "description": "IndieCare AI enables physical tagging and digital profiling through the proprietary 'Dog Aadhaar ID'. Using durable NFC QR tags with high-visibility reflective collar belts, every street dog is assigned an individual digital identity linked to photos, health records, sterilization status, and caretaker notes.",
        "steps": [
            ("Reflective Collar & NFC QR Tagging", "Each dog receives a safe, weatherproof reflective collar fitted with a durable NFC chip and QR code."),
            ("Digital Health Record Creation", "A digital profile is created on the IndieCare cloud platform recording vaccination dates, deworming history, and sterilization marks."),
            ("Instant Smartphone Scanning", "Anyone—vets, caregivers, municipal workers, or citizens—can scan the tag with any smartphone to view health status or report an incident."),
            ("Continuous Longitudinal Tracking", "Records stay updated throughout the dog's life, preventing unnecessary re-vaccination or lost medical histories.")
        ],
        "benefits": [
            "Immediate visual identification at night via reflective belts, reducing vehicular accidents",
            "Eliminates duplicate veterinary treatments and over-vaccination",
            "Enables swift contact tracing in bite or illness incidents",
            "Gives caregivers and municipal authorities a single source of truth"
        ],
        "faqs": [
            ("What happens if a collar is lost or damaged?", "The dog's profile remains secure in the database. A replacement tag can be assigned and linked to the existing record in seconds."),
            ("Is the collar comfortable for street dogs?", "Yes, the collars use soft, lightweight, weather-resistant nylon webbing designed specifically for active street dogs.")
        ]
    },
    {
        "slug": "veterinary-care-for-stray",
        "aliases": ["veterinary-care-for-stray", "veterinary-care-for-strays"],
        "num": "03",
        "title": "Veterinary Care for Stray Dogs",
        "tagline": "Veterinary care with trackable clinical records",
        "summary": "IndieCare AI supports veterinary interventions by maintaining structured medical records and treatment updates.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/delete-1.jpg",
        "description": "IndieCare AI supports veterinary interventions by maintaining structured medical records, OPD visit notes, and treatment updates for free-roaming dogs. This helps veterinary clinics, mobile dispensaries, and on-ground rescue teams coordinate clinical care, reduce duplication, and ensure timely follow-ups.",
        "steps": [
            ("Case Intake & Profile Lookup", "On arrival or field rescue, the dog's Dog Aadhaar tag is scanned to view previous surgeries, vaccinations, and allergies."),
            ("Clinical Diagnosis & Treatment Logging", "Veterinarians record diagnosis, medications administered, wound treatment progress, and follow-up schedules."),
            ("Caregiver Alignment", "Local feeders or shelter staff receive automatic reminders for post-treatment antibiotic doses or dressing changes."),
            ("Discharge & Territory Reintegration", "Health records document complete recovery prior to release into the exact originating territory as mandated by law.")
        ],
        "benefits": [
            "Transparent treatment history prevents counter-indicated medications",
            "Seamless coordination between private vets, NGO clinics, and city dispensaries",
            "Documented proof of veterinary care for compliance and community peace",
            "Direct reduction in prolonged animal suffering"
        ],
        "faqs": [
            ("Can private veterinary clinics access the platform?", "Yes, licensed vets can register on the platform to log street animal cases and verify medical history.")
        ]
    },
    {
        "slug": "stray-vaccination",
        "aliases": ["stray-vaccination"],
        "num": "04",
        "title": "Stray Anti-Rabies Vaccination",
        "tagline": "Verified vaccination drives for a rabies-free future",
        "summary": "IndieCare AI supports anti-rabies vaccination planning and execution by tracking who was vaccinated, where, and when.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/delete.jpg",
        "description": "IndieCare AI supports anti-rabies vaccination (ARV) planning and execution by digitally tracking which dogs were vaccinated, the vaccine batch used, precise geolocation, and booster due dates. Verified digital certificates provide municipal corporations and corporate campuses with indisputable proof of coverage.",
        "steps": [
            ("Territory Vaccination Planning", "Using baseline census data, vaccination teams map un-immunized packs to achieve the 70%+ herd immunity threshold."),
            ("Field Administration & Digital Verification", "Vets administer WHO-approved anti-rabies vaccines, instantly logging the animal ID, batch number, and administering doctor."),
            ("Digital Certificate Generation", "The platform generates a digital vaccination certificate accessible via the dog's Dog Aadhaar profile."),
            ("Annual Booster Alerts", "System triggers automated reminders to local caregivers and health departments 30 days prior to booster expiry.")
        ],
        "benefits": [
            "Verified progress toward the national 2030 rabies elimination deadline",
            "Eliminates paper registers that are easily lost or duplicated",
            "Protects citizens, workers, and students with auditable herd immunity",
            "Instant public reassurance during suspected bite inquiries"
        ],
        "faqs": [
            ("Why is tracking individual vaccination important?", "Without individual IDs, field teams frequently revaccinate friendly dogs while timid or elusive dogs remain unvaccinated.")
        ]
    },
    {
        "slug": "stray-dog-caregiver-program",
        "aliases": ["stray-dog-caregiver-program", "caregiver"],
        "num": "05",
        "title": "Dog Caregivers Program",
        "tagline": "Empowering community caregivers with structured tools",
        "summary": "IndieCare AI helps caregivers register dogs under their care, maintain medical records, and log feeding schedules.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/Dog-Caregivers.jpg",
        "description": "Community dog feeders and caregivers are the front line of humane animal management. IndieCare AI provides caregivers with digital tools to register dogs under their watch, record feeding spots, track medical needs, and report emergencies like bite incidents or sick dogs.",
        "steps": [
            ("Caregiver Onboarding", "Caregivers create a profile linked to their designated feeding wards or residential societies."),
            ("Pack Digital Enrolment", "Feeders register the dogs in their pack with photos, names, sterilization status, and vaccination history."),
            ("Responsible Feeding Coordination", "Logs designated feeding times and locations to avoid sanitation disputes with residents and RWAs."),
            ("Incident & Emergency Reporting", "Instant one-touch reporting for injured, abandoned, or aggressive animals requiring medical rescue.")
        ],
        "benefits": [
            "Bridges the gap between animal lovers and community residents",
            "Reduces neighborhood feeding conflicts through transparent scheduling",
            "Provides caregivers with formal recognition and legal clarity under ABC Rules",
            "Ensures dogs in care receive timely medical interventions"
        ],
        "faqs": [
            ("Is the caregiver app free for individual animal lovers?", "Yes, individual feeders and community volunteers can access caregiver tools on the mobile app.")
        ]
    },
    {
        "slug": "ngo-partnerships-for-stray-dog-welfare",
        "aliases": ["ngo-partnerships-for-stray-dog-welfare", "ngos"],
        "num": "06",
        "title": "NGOs & Dog Shelters Support",
        "tagline": "Streamlined operational management for animal shelters",
        "summary": "IndieCare AI helps NGOs and shelters maintain complete tracking of dogs in their care—OPD, vaccination, sterilization, and compliance.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/NGOs.jpg",
        "description": "IndieCare AI partners with animal welfare NGOs and shelter operators to streamline field pickups, clinic admissions, Animal Birth Control (ABC) surgeries, post-operative recovery, and municipal reporting. The platform replaces paper registers with auditable digital tracking.",
        "steps": [
            ("Pickup & Intake Documentation", "Field rescue vans document incoming dogs with pickup location GPS and preliminary health checks."),
            ("Surgical & Sterilization Logging", "Surgeons and veterinary technicians record sterilization details, ear-notching, and post-op antibiotics."),
            ("Kennel & Recovery Management", "Staff track daily healing, feeding, and medical clearance in shelter wards."),
            ("Geo-Verified Release", "Dogs are returned to the exact pickup coordinates with automated photographic documentation for municipal audits.")
        ],
        "benefits": [
            "Zero dispute with municipal authorities regarding ABC numbers",
            "Guarantees compliance with AWBI and ABC Rules 2023 guidelines",
            "Reduces administrative workload for shelter doctors and volunteers",
            "Provides transparent metrics for donors and CSR sponsors"
        ],
        "faqs": [
            ("How does this help NGOs secure government ABC contracts?", "Municipalities require auditable data. IndieCare provides full digital proof of intake, surgery, and release.")
        ]
    },
    {
        "slug": "stray-adoption",
        "aliases": ["stray-adoption"],
        "num": "07",
        "title": "Stray Adoption",
        "tagline": "Giving native Indie dogs loving forever homes",
        "summary": "IndieCare AI supports adoption coordination by maintaining dog profiles, medical history, and verified health documentation.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/Stray-Adoption.jpg",
        "description": "IndieCare AI supports ethical, responsible adoption of native Indian dogs (Indies). By providing potential adopters with verified health backgrounds, vaccination certificates, behavioral assessments, and sterilization records, we make adoption decisions confident and transparent.",
        "steps": [
            ("Profile & Behavioral Assessment", "Rescued pups and young adult Indies undergo health checks and temperament observation."),
            ("Transparent Listing", "Adoption profiles showcase high-resolution photos, personality traits, and complete medical milestones."),
            ("Adopter Screening & Matching", "Prospective families submit applications to ensure safe environments and lifestyle compatibility."),
            ("Lifelong Medical Continuity", "The dog's Dog Aadhaar digital record transfers seamlessly to the new pet parent.")
        ],
        "benefits": [
            "Promotes resilient, intelligent native Indie dogs over illegal puppy mills",
            "Guarantees that adopted animals are fully vaccinated and dewormed",
            "Reduces shelter overcrowding and abandonment rates",
            "Provides post-adoption guidance and caregiver support"
        ],
        "faqs": [
            ("Why adopt an Indie dog instead of a pedigree breed?", "Indies have robust natural immunity, adapt effortlessly to Indian climates, and make fiercely loyal companions.")
        ]
    },
    {
        "slug": "stray-fostering",
        "aliases": ["stray-fostering"],
        "num": "08",
        "title": "Stray Fostering",
        "tagline": "Safe temporary shelter for healing and socialization",
        "summary": "IndieCare AI supports fostering workflows by maintaining the dog’s profile, medical records, and follow-up requirements.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/Stray-Fostering.jpg",
        "description": "Temporary fostering provides crucial recovery space for post-surgery strays, injured animals, orphaned pups, and dogs preparing for adoption. IndieCare AI connects temporary foster homes with veterinary coordinators, keeping treatment instructions and milestones synchronized.",
        "steps": [
            ("Foster Home Registry", "Compassionate citizens register available foster capacity (e.g. pups, convalescing adults)."),
            ("Case Handover & Medical Briefing", "Fosters receive the dog's complete medical history, prescribed medicines, and dietary guidelines."),
            ("Daily Recovery Updates", "Fosters log recovery milestones and photos directly on the platform for vet review."),
            ("Adoption Transition or Safe Release", "Upon complete recovery, the animal transitions to permanent adoption or territorial return.")
        ],
        "benefits": [
            "Frees up emergency shelter kennels for critical cases",
            "Accelerates post-operative recovery in quiet home environments",
            "Socializes traumatized street dogs for family life",
            "Maintains continuous veterinary supervision during foster periods"
        ],
        "faqs": [
            ("Does IndieCare provide medical support for foster dogs?", "Yes, foster cases remain linked to our partner veterinary clinics and NGO medical sponsorships.")
        ]
    },
    {
        "slug": "community-outreach",
        "aliases": ["community-outreach"],
        "num": "09",
        "title": "Community Outreach & Education",
        "tagline": "Building empathy, awareness, and safe coexistence",
        "summary": "IndieCare AI supports community coordination by connecting Local Bodies, NGOs, caregivers, and citizens on one platform.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/Community-Outreach.jpg",
        "description": "Conflict between humans and stray dogs is predominantly driven by fear, misinformation, and lack of awareness. IndieCare AI conducts structured community outreach workshops for housing societies (RWAs), corporate campuses, educational institutes, and municipal wards.",
        "steps": [
            ("Understanding Canine Body Language", "Teaching children, security guards, and residents how to recognize stress, fear, and friendly signals in dogs."),
            ("Bite Prevention & Safe Walking", "Practical instructions on avoiding nighttime bike chase triggers, safe posturing, and first-aid protocols."),
            ("Designated Feeding Guidelines", "Helping RWAs and caregivers establish hygienic feeding zones away from entry gates and play areas."),
            ("Legal Framework Briefings", "Educating management committees on Supreme Court rulings, ABC Rules 2023, and cruelty prevention laws.")
        ],
        "benefits": [
            "Measurable decline in dog-bite incidents and frantic chase reactions",
            "De-escalates intense RWA-caregiver disputes through legal clarity",
            "Transforms fearful residents into proactive neighborhood guardians",
            "Creates a culture of compassionate, informed urban coexistence"
        ],
        "faqs": [
            ("Can our residential society request an awareness workshop?", "Yes, RWAs and corporate facilities can book an on-site or virtual workshop via our contact form.")
        ]
    },
    {
        "slug": "stray-record-keeping",
        "aliases": ["stray-record-keeping"],
        "num": "10",
        "title": "Stray Record Keeping",
        "tagline": "A centralized digital registry solving data scarcity",
        "summary": "IndieCare AI establishes a permanent centralized cloud database for street animal demographics and health history.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/Tagging-and-Digital-Profiling.jpg",
        "description": "Estimates of stray dog populations across India have historically suffered from massive discrepancies due to the total absence of a centralized animal registry. IndieCare AI delivers an enterprise-grade cloud database enabling municipalities, institutions, and research universities to track populations longitudinally.",
        "steps": [
            ("Standardized Data Schema", "Captures standardized attributes: demographic, geographic, surgical, vaccination, and behavioral markers."),
            ("Role-Based Cloud Access", "Secure access tiers for municipal officials, veterinarians, NGO staff, and field enumerators."),
            ("Dynamic Analytical Dashboards", "Visual heatmaps of sterilization density, bite incident clusters, and vaccination coverage rates."),
            ("Audit Readiness & Export", "Generates compliant reports for state animal welfare boards, municipal audits, and academic studies.")
        ],
        "benefits": [
            "Replaces untrackable paper paperwork with encrypted, permanent records",
            "Enables evidence-based policy making for urban planners and health commissioners",
            "Provides transparent metrics for CSR compliance and sustainability reporting",
            "Academic data integrity validated in partnership with IIT Guwahati"
        ],
        "faqs": [
            ("Is the data exportable for municipal GIS systems?", "Yes, IndieCare supports standardized GIS and CSV exports compatible with municipal smart city systems.")
        ]
    },
    {
        "slug": "stray-dog-incident-reporting",
        "aliases": ["stray-dog-incident-reporting"],
        "num": "11",
        "title": "Incidence Reporting",
        "tagline": "Instant QR-based citizen reporting for stray dog situations",
        "summary": "Scan the QR code to instantly report dog bites, sick/injured strays, aggressive dogs, or vaccination requirements.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/Scientific-Enumeration-Survey-1.jpg",
        "description": "IndieCare AI provides a frictionless incident reporting mechanism accessible via the dog's collar QR code, web portal, or mobile app. Citizens, security teams, and caregivers can quickly report dog bites, aggressive behavior, sick/injured animals, or abandonment.",
        "steps": [
            ("One-Click QR Code Scanning", "Scan the collar of the dog involved or open the web reporting portal on any smartphone."),
            ("Select Incident Category", "Choose: Dog Bite, Sick/Injured Animal, Aggressive Dog, Vaccination Request, or Abandoned Pet."),
            ("Geolocation & Photo Upload", "System automatically attaches GPS location and lets the reporter attach evidence photos and notes."),
            ("Automated Dispatch & Resolution", "Tickets dispatch immediately to the local municipal ward officer, partner NGO rescue van, or community vet.")
        ],
        "benefits": [
            "Dramatically cuts emergency response time for injured animals",
            "Provides objective evidence in bite investigations, identifying the exact dog",
            "Helps animal control teams intervene before behavioral issues escalate",
            "Keeps reporters updated on rescue progress and treatment resolution"
        ],
        "faqs": [
            ("What should I do immediately if bitten by a stray dog?", "Wash the wound thoroughly with soap and running water for 15 minutes, visit a hospital for Anti-Rabies Vaccine (ARV) and Immunoglobulin, and report the incident on IndieCare.")
        ]
    }
]

# List of 5 Stakeholders with verified details
stakeholders_catalog = [
    {
        "slug": "governments-corporations",
        "aliases": ["governments-corporations", "government-corporate-partnerships-stray-dogs"],
        "num": "01",
        "title": "Governments & Municipal Corporations",
        "audience": "Urban Local Bodies, Municipal Commissioners, City Health Departments",
        "summary": "IndieCare AI offers Local Bodies scientific enumeration, Dog Aadhaar registration, vaccination tracking, and NGO monitoring.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/Governments-Corporations-1.jpg",
        "challenges": [
            "Inaccurate or nonexistent stray population census leading to misallocated ABC funds",
            "Lack of visibility into NGO ABC surgery throughput and post-op release compliance",
            "Escalating public anger, social media controversies, and legal notices over dog bite incidents",
            "Pressure to comply strictly with Animal Birth Control (ABC) Rules 2023 and NAPRE 2030 targets"
        ],
        "solutions": [
            ("Ward-Wise Scientific Enumeration", "Map every stray dog ward-by-ward using GPS motorcycle routes and photo-verified algorithms. Proven at Panvel Municipal Corporation."),
            ("Dog Aadhaar Medical Registry", "Issue NFC QR collar belts with reflective bands, establishing an immutable municipal animal health register."),
            ("NGO & Shelter Performance Monitoring", "Audit intake, surgery records, ear-notching, recovery periods, and exact release coordinates in real time."),
            ("NAPRE & Rabies Eradication Dashboards", "City-wide analytics tracking anti-rabies vaccination coverage toward the 70% herd immunity threshold.")
        ],
        "evidence": "Panvel Municipal Corporation in Maharashtra deployed IndieCare AI to become India's first city with a photo-verified register of every stray dog across residential, industrial, and rural wards. Over 25,000 dogs mapped to date."
    },
    {
        "slug": "corporates-industries-campuses",
        "aliases": ["corporates-industries-campuses"],
        "num": "02",
        "title": "Corporates, Industries & Campuses",
        "audience": "Refineries, Industrial Parks, Tech Campuses, University Grounds, Port Trusts",
        "summary": "Structured stray dog management to keep large facilities, factory perimeters, and campuses rabies-free and safe.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/Corporates-Industries-Campuses-1.jpg",
        "challenges": [
            "Safety risks for shift workers, contract labor, and night visitors in unmanaged factory perimeters",
            "Vehicular collisions with street dogs causing plant accidents and equipment damage",
            "Severe legal, brand, and regulatory fallout from bite incidents under workplace safety norms",
            "Need for humane, non-relocating solutions compliant with Indian animal protection laws"
        ],
        "solutions": [
            ("Perimeter Dog Population Management", "Conduct full on-site enumeration of campus dog packs, cataloguing physical attributes and temperament."),
            ("100% Anti-Rabies Vaccination & Tagging", "Deworm, vaccinate, and tag all resident dogs with reflective collars for night-shift visibility."),
            ("Controlled Feeding Zone Protocols", "Establish designated feeding and water stations away from main factory gates, loading docks, and cafeterias."),
            ("Security & Guard Sensitization", "Train campus security staff on canine body language, bite deterrence, and incident response.")
        ],
        "evidence": "Successfully implemented across massive 500+ acre industrial refineries, university campuses, and manufacturing facilities across India."
    },
    {
        "slug": "ngos-dog-shelters",
        "aliases": ["ngos-dog-shelters", "ngos"],
        "num": "03",
        "title": "NGOs & Dog Shelters",
        "audience": "Animal Welfare Organizations, Rescue Shelters, ABC Project Implementing Agencies",
        "summary": "Operational support for shelters and NGOs running field rescues, sterilization surgeries, and shelter care.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/NGOs-Dog-Shelters-2.jpg",
        "challenges": [
            "Overwhelming paper-based record keeping for hundreds of monthly sterilization and OPD cases",
            "Audit disputes with municipal bodies over surgery counts and verified dog releases",
            "Difficulty maintaining longitudinal medical histories for recurring shelter patients",
            "Funding and grant limitations caused by lack of verifiable, structured impact data"
        ],
        "solutions": [
            ("Digital ABC & Sterilization Records", "Document patient intake, surgeon logs, ear-notching, post-operative antibiotic courses, and release coordinates."),
            ("Automated Municipal Reporting", "Generate exportable, tamper-proof reports formatted to municipal health department requirements."),
            ("Kennel & Ward Management", "Track medication schedules, foster placements, and adoption readiness in real time."),
            ("Donor & CSR Transparency", "Share verified rescue data and photographic impact evidence with institutional donors.")
        ],
        "evidence": "Partnered with prominent animal shelters across Mumbai and Maharashtra to streamline hundreds of ABC surgeries per month."
    },
    {
        "slug": "animal-caregivers",
        "aliases": ["animal-caregivers", "caregiver"],
        "num": "04",
        "title": "Animal Caregivers & Colony Feeders",
        "audience": "Community Dog Caregivers, Neighborhood Volunteers, Street Dog Feeders",
        "summary": "Support for caregivers backed by individual dog profiles, medical reminders, and dispute resolution tools.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/Dog-Caregivers.jpg",
        "challenges": [
            "Hostile confrontations and harassment from RWAs and neighbors over street dog feeding",
            "Difficulty tracking vaccination schedules and sterilization dates for large dog packs",
            "Heavy financial burden and emotional exhaustion during emergency medical rescue situations",
            "Lack of formal recognition or legal protection despite performing vital community service"
        ],
        "solutions": [
            ("Official Caregiver Registration", "Register as an acknowledged community caregiver linked to designated local packs and feeding spots."),
            ("Pack Health & Reminder Alerts", "Receive automated SMS/app notifications for annual anti-rabies boosters and deworming cycles."),
            ("Responsible Feeding Documentation", "Formally document feeding schedules to demonstrate hygiene compliance and defuse RWA complaints."),
            ("One-Touch Emergency Assistance", "Access partner veterinary networks and rescue hotlines when animals fall sick or get injured.")
        ],
        "evidence": "Hundreds of dedicated caregivers across Mumbai neighborhoods utilize IndieCare AI to organize feeding rounds and track medical care."
    },
    {
        "slug": "veterinary",
        "aliases": ["veterinary", "veterinarians"],
        "num": "05",
        "title": "Veterinary Clinics & Practitioners",
        "audience": "Licensed Veterinarians, Mobile Clinic Units, Veterinary Surgeons",
        "summary": "Structured veterinary platform with trackable treatment history, vaccination registers, and client management.",
        "image": "https://indiecare.ai/wp-content/uploads/2026/03/delete-1.jpg",
        "challenges": [
            "Incomplete patient medical history when stray dogs are brought in by different volunteers",
            "Risk of duplicate anesthesia, antibiotic overdosage, or repeated anti-rabies vaccinations",
            "Time-consuming paperwork and manual certificate generation for street animal drives",
            "Difficulty tracking post-operative complications once animals are released back to streets"
        ],
        "solutions": [
            ("Instant Tag Scan Clinical History", "Scan the dog's NFC QR tag on arrival to immediately access past surgical notes and medications."),
            ("Digital Vaccination Certification", "Issue cloud-verified anti-rabies certificates with one click directly into the dog's permanent profile."),
            ("Surgical & Treatment Documentation", "Log sterilization dates, wound debridement notes, and diagnostic lab results in structured fields."),
            ("Caregiver Treatment Continuity", "Send automated medication instructions and follow-up alerts directly to the registered caregiver.")
        ],
        "evidence": "Connecting veterinary clinics with municipal programs and community rescue networks for seamless clinical continuity."
    }
]

# =========================================================================
# BUILD ALL-SERVICES PAGE (all-services/index.html)
# =========================================================================
def build_all_services():
    ensure_dir('all-services')
    head = get_head(
        title="All Services — Scientific Stray Dog Management Solutions",
        description="Explore IndieCare AI's comprehensive suite of 11 scientific stray dog management solutions: enumeration, Dog Aadhaar, vaccination, veterinary care, and incident reporting.",
        canonical_url="https://indiecare.ai/all-services/",
        depth=1
    )
    header = get_header(active_nav="services", depth=1)
    footer = get_footer(depth=1)

    cards_html = []
    for s in services_catalog:
        cards_html.append(f'''
      <a class="feature-card" href="../{s['slug']}/" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; justify-content: space-between;">
        <div>
          <div class="card-thumb">
            <img src="{s['image']}" alt="{s['title']}" loading="lazy">
          </div>
          <span class="card-num">SERVICE {s['num']}</span>
          <h3>{s['title']}</h3>
          <p>{s['summary']}</p>
        </div>
        <span class="card-link">
          Explore Service Details <span>→</span>
        </span>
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
      <span class="current">All Services</span>
    </nav>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow">Solutions Portfolio</div>
        <h1>11 Integrated Services for Humane Stray Dog Management.</h1>
        <p class="lead">
          IndieCare AI delivers an integrated suite of field operations and AI technology solutions. Deployed either as comprehensive municipal programs or targeted standalone services.
        </p>
        <div class="page-hero-meta">
          <span class="pill">One Health Aligned</span>
          <span class="pill">ABC Rules 2023 Compliant</span>
          <span class="pill">Field-Tested</span>
        </div>
      </div>
      <div class="page-hero-visual" style="background: radial-gradient(circle at 50% 50%, #204d49 0%, #102831 100%); display: flex; align-items: center; justify-content: center; padding: 24px; min-height: 380px;">
        <img src="https://indiecare.ai/wp-content/uploads/2026/06/image-16-2.png" alt="IndieCare AI digital dog identity interface" style="max-height: 340px; width: auto; object-fit: contain; filter: drop-shadow(0 16px 36px rgba(0,0,0,0.35));" loading="lazy">
      </div>
    </div>
  </div>
</section>

<!-- Services Grid -->
<section class="section" style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="section-head center">
      <div class="eyebrow">SOLUTIONS CATALOG</div>
      <h2>Every service required for peaceful coexistence.</h2>
      <p class="muted">Click on any service below to examine the field methodology, technology integration, and stakeholder benefits.</p>
    </div>

    <div class="grid-3">
      {cards_joined}
    </div>
  </div>
</section>

<!-- Program vs Standalone Explanation -->
<section class="section" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="case-study">
      <div class="case-study-grid">
        <div>
          <div class="eyebrow">Implementation Models</div>
          <h3>Comprehensive Programs vs. Standalone Services</h3>
          <p style="color: var(--muted); font-size: 16px; line-height: 1.7; margin-bottom: 20px;">
            Depending on your institutional requirements, IndieCare AI services can be engaged individually (such as a ward-wide enumeration census or factory vaccination drive) or as an end-to-end One Health program encompassing census, sterilization monitoring, tagging, and 24/7 incident reporting.
          </p>
          <div class="stat-pill-row">
            <span class="stat-pill"><strong>Comprehensive:</strong> Full City-Wide Management</span>
            <span class="stat-pill"><strong>Targeted:</strong> Rapid Enumeration Census</span>
            <span class="stat-pill"><strong>Institutional:</strong> Campus Safety Perimeters</span>
          </div>
          <div style="margin-top: 28px;">
            <a class="btn btn-primary" href="#contact">Consult With Our Operations Team <span class="arrow">→</span></a>
          </div>
        </div>
        <div style="border-radius: var(--radius-md); overflow: hidden; background: #183a37;">
          <img src="https://indiecare.ai/wp-content/uploads/2026/02/WhatsApp-Image-2026-02-07-at-9.07.36-AM-2-700x700.jpeg" alt="IndieCare community feeding and field operations" style="width: 100%; height: 100%; object-fit: cover;">
        </div>
      </div>
    </div>
  </div>
</section>

{footer}
'''

    with open('all-services/index.html', 'w') as f:
        f.write(head + body)
    print("Built all-services/index.html")

# =========================================================================
# BUILD STAKEHOLDERS PAGE (stakeholders/index.html)
# =========================================================================
def build_all_stakeholders():
    ensure_dir('stakeholders')
    head = get_head(
        title="Stakeholders — Tailored Stray Dog Management",
        description="Audience-based stray dog solutions for Municipal Corporations, Corporates, Campuses, NGOs, Animal Caregivers, and Veterinarians.",
        canonical_url="https://indiecare.ai/stakeholders/",
        depth=1
    )
    header = get_header(active_nav="stakeholders", depth=1)
    footer = get_footer(depth=1)

    cards_html = []
    for s in stakeholders_catalog:
        cards_html.append(f'''
      <a class="feature-card" href="../{s['slug']}/" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; justify-content: space-between;">
        <div>
          <div class="card-thumb">
            <img src="{s['image']}" alt="{s['title']}" loading="lazy">
          </div>
          <span class="card-num">AUDIENCE {s['num']}</span>
          <h3>{s['title']}</h3>
          <p style="font-size: 13px; color: var(--teal); font-weight: 700; margin-bottom: 8px;">{s['audience']}</p>
          <p>{s['summary']}</p>
        </div>
        <span class="card-link">
          View Stakeholder Solutions <span>→</span>
        </span>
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
      <span class="current">Stakeholders</span>
    </nav>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow">Audience-Specific Portals</div>
        <h1>Tailored Solutions for Every Stray Dog Stakeholder.</h1>
        <p class="lead">
          Humane stray dog management succeeds only when all key groups collaborate on a unified digital platform. Explore customized capabilities built specifically for your organization.
        </p>
        <div class="page-hero-meta">
          <span class="pill">Municipal Bodies</span>
          <span class="pill">Industrial Plants</span>
          <span class="pill">Shelters & Feeders</span>
        </div>
      </div>
      <div class="page-hero-visual">
        <img src="https://indiecare.ai/wp-content/uploads/2026/03/Governments-Corporations-1.jpg" alt="IndieCare stakeholders" loading="lazy">
      </div>
    </div>
  </div>
</section>

<!-- Stakeholders Grid -->
<section class="section" style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="section-head center">
      <div class="eyebrow">CHOOSE YOUR ROLE</div>
      <h2>Engineered for your exact compliance and operational needs.</h2>
      <p class="muted">Select your organization type below to discover relevant workflows, features, and case studies.</p>
    </div>

    <div class="grid-3">
      {cards_joined}
    </div>
  </div>
</section>

{footer}
'''

    with open('stakeholders/index.html', 'w') as f:
        f.write(head + body)
    print("Built stakeholders/index.html")

# =========================================================================
# BUILD INDIVIDUAL SERVICE DETAIL PAGES (11 Pages)
# =========================================================================
def build_service_detail_pages():
    for s in services_catalog:
        slug = s['slug']
        ensure_dir(slug)
        head = get_head(
            title=f"{s['title']} — IndieCare AI Services",
            description=f"{s['summary']} Aligned with ABC Rules 2023 and One Health principles.",
            canonical_url=f"https://indiecare.ai/{slug}/",
            depth=1
        )
        header = get_header(active_nav="services", depth=1)
        footer = get_footer(depth=1)

        # Steps HTML
        steps_html = []
        for i, (title, desc) in enumerate(s['steps'], 1):
            steps_html.append(f'''
        <div class="step-item">
          <div class="step-badge">{i:02d}</div>
          <div class="step-content">
            <h3>{title}</h3>
            <p>{desc}</p>
          </div>
        </div>
''')
        steps_joined = '\n'.join(steps_html)

        # Benefits HTML
        benefits_html = []
        for b in s['benefits']:
            benefits_html.append(f'''
          <li style="display: flex; gap: 12px; align-items: flex-start; margin-bottom: 14px; font-size: 15px; color: var(--ink);">
            <span style="color: var(--teal); font-weight: 700; font-size: 18px; line-height: 1;">✓</span>
            <span>{b}</span>
          </li>
''')
        benefits_joined = '\n'.join(benefits_html)

        # FAQs HTML
        faqs_html = []
        for q, a in s.get('faqs', []):
            faqs_html.append(f'''
        <div class="accordion-item">
          <button class="accordion-trigger" type="button">
            <span>{q}</span>
            <span class="accordion-icon">+</span>
          </button>
          <div class="accordion-panel">
            <p>{a}</p>
          </div>
        </div>
''')
        faqs_joined = '\n'.join(faqs_html)
        faq_section = f'''
<section class="section" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container" style="max-width: 860px;">
    <div class="section-head center">
      <div class="eyebrow">FREQUENTLY ASKED QUESTIONS</div>
      <h2>Questions about {s['title']}</h2>
    </div>
    <div class="accordion">
      {faqs_joined}
    </div>
  </div>
</section>
''' if faqs_html else ''

        # Related Services Cross-links
        related_services = [other for other in services_catalog if other['slug'] != slug][:3]
        related_html = []
        for rel in related_services:
            related_html.append(f'''
        <div class="feature-card">
          <div>
            <span class="card-num">SERVICE {rel['num']}</span>
            <h3>{rel['title']}</h3>
            <p>{rel['summary']}</p>
          </div>
          <a class="card-link" href="../{rel['slug']}/">Learn More <span>→</span></a>
        </div>
''')
        related_joined = '\n'.join(related_html)

        # Video Showcase for Tagging & Digital Profiling
        video_showcase = ""
        if slug == "tagging-and-digital-profiling":
            video_showcase = '''
<!-- Video Showcase for Tagging & Digital Profiling -->
<section class="section" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container" style="max-width: 960px;">
    <div class="section-head center">
      <div class="eyebrow">DOG AADHAAR IN ACTION</div>
      <h2>Watch How AI Facial Profiling Works</h2>
      <p class="muted">See how a single photo taken in the field translates into a verified digital identity and permanent care record.</p>
    </div>
    <div style="border-radius: var(--radius-lg); overflow: hidden; box-shadow: 0 20px 50px rgba(16,40,49,0.12); background: #000; aspect-ratio: 16/9; max-width: 860px; margin: 0 auto;">
      <video controls playsinline preload="metadata" poster="../assets/video/indiecare-hero-poster.jpg" style="width: 100%; height: 100%; object-fit: contain;">
        <source src="../assets/video/indiecare-explainer.mp4" type="video/mp4">
        Your browser does not support the video tag.
      </video>
    </div>
  </div>
</section>
'''

        body = f'''
{header}

<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../">Home</a>
      <span class="sep">/</span>
      <a href="../all-services/">Solutions</a>
      <span class="sep">/</span>
      <span class="current">{s['title']}</span>
    </nav>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow">Service {s['num']} · One Health</div>
        <h1>{s['title']}</h1>
        <p class="lead">{s['description']}</p>
        <div style="display: flex; gap: 14px; flex-wrap: wrap;">
          <a class="btn btn-primary" href="#inquiry">Inquire About This Service <span class="arrow">→</span></a>
          <a class="btn btn-outline" href="#process">See Methodology</a>
        </div>
      </div>
      <div class="page-hero-visual">
        <img src="{s['image']}" alt="{s['title']}" loading="lazy">
      </div>
    </div>
  </div>
</section>

<!-- Methodology & Process Section -->
<section class="section" id="process" style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="case-study-grid">
      <div>
        <div class="eyebrow">HOW IT WORKS</div>
        <h2>Step-by-step field methodology.</h2>
        <p class="muted" style="margin-bottom: 32px;">Structured, verified execution guaranteeing data integrity and animal welfare compliance.</p>
        <div>
          {steps_joined}
        </div>
      </div>
      <div style="background: var(--pale); border: 1px solid #c2e6d8; border-radius: var(--radius-md); padding: 36px; height: fit-content;">
        <h3 style="font-size: 22px; margin-bottom: 18px; color: var(--ink);">Key Stakeholder Benefits</h3>
        <ul style="list-style: none; padding: 0; margin: 0 0 28px;">
          {benefits_joined}
        </ul>
        <div style="border-top: 1px solid #bce1d3; padding-top: 24px;">
          <p style="font-size: 13.5px; color: var(--muted); margin-bottom: 16px;">
            Need this service customized for your city ward or industrial premises?
          </p>
          <a class="btn btn-primary" href="#inquiry" style="width: 100%;">Speak to an Operations Lead <span class="arrow">→</span></a>
        </div>
      </div>
    </div>
  </div>
</section>

{video_showcase}

{faq_section}

<!-- Related Services Section -->
<section class="section" style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">RELATED CAPABILITIES</div>
      <h2>Explore complementary services.</h2>
    </div>
    <div class="grid-3">
      {related_joined}
    </div>
  </div>
</section>

<!-- Page Specific Callback Section -->
<section class="section" id="inquiry" style="background: var(--paper);">
  <div class="container" style="max-width: 760px;">
    <div class="section-head center">
      <div class="eyebrow">DIRECT CONSULTATION</div>
      <h2>Request a consultation for {s['title']}</h2>
      <p class="muted">Leave your details below and our operations director will reach out within 24 hours.</p>
    </div>
    <form class="contact-form" style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; text-align: left;">
      <input name="name" required placeholder="Full name" aria-label="Full name">
      <input name="phone" required type="tel" placeholder="Mobile / Phone number" aria-label="Phone number">
      <input name="email" required type="email" placeholder="Official / Personal email" aria-label="Email" style="grid-column: span 2;">
      <input name="organization" placeholder="Organization / Municipal Ward / Society" aria-label="Organization" style="grid-column: span 2;">
      <button type="submit" style="grid-column: span 2; margin-top: 6px;">Submit Consultation Request →</button>
      <p class="form-status" style="grid-column: span 2;" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>

{footer}
'''

        with open(f"{slug}/index.html", 'w') as f:
            f.write(head + body)
        print(f"Built service detail: {slug}/index.html")

        # Create alias folders if any (e.g. caregiver, ngos)
        for alias in s.get('aliases', []):
            if alias != slug:
                ensure_dir(alias)
                with open(f"{alias}/index.html", 'w') as f:
                    f.write(head.replace(f"https://indiecare.ai/{slug}/", f"https://indiecare.ai/{alias}/") + body)

# =========================================================================
# BUILD INDIVIDUAL STAKEHOLDER DETAIL PAGES (5 Pages)
# =========================================================================
def build_stakeholder_detail_pages():
    for s in stakeholders_catalog:
        slug = s['slug']
        ensure_dir(slug)
        head = get_head(
            title=f"{s['title']} — IndieCare AI Solutions",
            description=f"{s['summary']} Engineered for compliance with ABC Rules 2023.",
            canonical_url=f"https://indiecare.ai/{slug}/",
            depth=1
        )
        header = get_header(active_nav="stakeholders", depth=1)
        footer = get_footer(depth=1)

        # Challenges list
        challenges_html = []
        for c in s['challenges']:
            challenges_html.append(f'''
          <li style="display: flex; gap: 12px; align-items: flex-start; margin-bottom: 14px; font-size: 15px; color: var(--ink);">
            <span style="color: #b84b4b; font-weight: 700; font-size: 16px; line-height: 1.2;">✕</span>
            <span>{c}</span>
          </li>
''')
        challenges_joined = '\n'.join(challenges_html)

        # Solutions list
        solutions_html = []
        for i, (title, desc) in enumerate(s['solutions'], 1):
            solutions_html.append(f'''
        <div class="step-item">
          <div class="step-badge">{i:02d}</div>
          <div class="step-content">
            <h3>{title}</h3>
            <p>{desc}</p>
          </div>
        </div>
''')
        solutions_joined = '\n'.join(solutions_html)

        # Video Showcase for Tagging & Digital Profiling
        video_showcase = ""
        if slug == "tagging-and-digital-profiling":
            video_showcase = '''
<!-- Video Showcase for Tagging & Digital Profiling -->
<section class="section" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container" style="max-width: 960px;">
    <div class="section-head center">
      <div class="eyebrow">DOG AADHAAR IN ACTION</div>
      <h2>Watch How AI Facial Profiling Works</h2>
      <p class="muted">See how a single photo taken in the field translates into a verified digital identity and permanent care record.</p>
    </div>
    <div style="border-radius: var(--radius-lg); overflow: hidden; box-shadow: 0 20px 50px rgba(16,40,49,0.12); background: #000; aspect-ratio: 16/9; max-width: 860px; margin: 0 auto;">
      <video controls playsinline preload="metadata" poster="../assets/video/indiecare-hero-poster.jpg" style="width: 100%; height: 100%; object-fit: contain;">
        <source src="../assets/video/indiecare-explainer.mp4" type="video/mp4">
        Your browser does not support the video tag.
      </video>
    </div>
  </div>
</section>
'''

        body = f'''
{header}

<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../">Home</a>
      <span class="sep">/</span>
      <a href="../stakeholders/">Stakeholders</a>
      <span class="sep">/</span>
      <span class="current">{s['title']}</span>
    </nav>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow">Audience: {s['audience']}</div>
        <h1>{s['title']}</h1>
        <p class="lead">{s['summary']}</p>
        <div style="display: flex; gap: 14px; flex-wrap: wrap;">
          <a class="btn btn-primary" href="#contact">Get in Touch <span class="arrow">→</span></a>
          <a class="btn btn-outline" href="#solutions">Explore Solutions</a>
        </div>
      </div>
      <div class="page-hero-visual">
        <img src="{s['image']}" alt="{s['title']}" loading="lazy">
      </div>
    </div>
  </div>
</section>

<!-- Challenges Section -->
<section class="section" style="background: var(--white); border-bottom: 1px solid var(--line);">
  <div class="container">
    <div class="case-study-grid">
      <div>
        <div class="eyebrow" style="color: #b84b4b;">COMMON BOTTLENECKS</div>
        <h2>Challenges faced by {s['title']}.</h2>
        <p class="muted" style="margin-bottom: 24px;">Traditional stray dog handling methods often fail due to missing data, lack of compliance, and escalating community friction.</p>
        <ul style="list-style: none; padding: 0; margin: 0;">
          {challenges_joined}
        </ul>
      </div>
      <div style="background: var(--pale); border: 1px solid #c2e6d8; border-radius: var(--radius-md); padding: 36px;">
        <div class="eyebrow">PROVEN TRACK RECORD</div>
        <h3 style="font-size: 22px; margin-bottom: 14px;">Real-World Evidence</h3>
        <p style="color: var(--ink); font-size: 15px; line-height: 1.7; margin-bottom: 20px;">
          {s['evidence']}
        </p>
        <a class="btn btn-outline" href="../projects/" style="width: 100%;">View Projects & Evidence <span class="arrow">→</span></a>
      </div>
    </div>
  </div>
</section>

<!-- Tailored Solutions Section -->
<section class="section" id="solutions" style="background: var(--paper); border-bottom: 1px solid var(--line);">
  <div class="container" style="max-width: 920px;">
    <div class="section-head center">
      <div class="eyebrow">INDIECARE CAPABILITIES</div>
      <h2>How IndieCare AI delivers structured results.</h2>
      <p class="muted">A verified, data-backed operational workflow tailored to your administrative mandate.</p>
    </div>
    <div style="background: var(--white); border: 1px solid var(--line); border-radius: var(--radius-md); padding: 40px;">
      {solutions_joined}
    </div>
  </div>
</section>

{footer}
'''

        with open(f"{slug}/index.html", 'w') as f:
            f.write(head + body)
        print(f"Built stakeholder detail: {slug}/index.html")

        # Handle aliases
        for alias in s.get('aliases', []):
            if alias != slug:
                ensure_dir(alias)
                with open(f"{alias}/index.html", 'w') as f:
                    f.write(head.replace(f"https://indiecare.ai/{slug}/", f"https://indiecare.ai/{alias}/") + body)

print("Services and Stakeholders builders ready.")
