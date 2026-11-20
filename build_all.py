import time
from build_site_pages import build_homepage, build_about_us
from build_site_services_stakeholders import (
    build_all_services, build_service_detail_pages,
    build_all_stakeholders, build_stakeholder_detail_pages
)
from build_site_remaining_pages import (
    build_careers, build_projects, build_media,
    build_blog_hub, build_newsletters, build_blog_articles,
    build_policy_pages
)

def main():
    start = time.time()
    print("=" * 60)
    print("STARTING INDIECARE AI COMPLETE MULTI-PAGE REDESIGN BUILD")
    print("=" * 60)

    print("\n>>> Phase 1: Building Homepage...")
    build_homepage()

    print("\n>>> Phase 2: Building Main Pages...")
    build_about_us()
    build_all_services()
    build_all_stakeholders()
    build_careers()
    build_projects()
    build_media()
    build_blog_hub()
    build_newsletters()

    print("\n>>> Phase 3: Building Service Detail Pages (11 Services)...")
    build_service_detail_pages()

    print("\n>>> Phase 4: Building Stakeholder Detail Pages (5 Stakeholders)...")
    build_stakeholder_detail_pages()

    print("\n>>> Phase 5: Building Blog Article Detail Pages (27 Articles)...")
    build_blog_articles()

    print("\n>>> Phase 6: Building Supporting Policy Pages...")
    build_policy_pages()

    elapsed = time.time() - start
    print("\n" + "=" * 60)
    print(f"BUILD COMPLETED IN {elapsed:.2f}s")
    print("=" * 60)

if __name__ == "__main__":
    main()
