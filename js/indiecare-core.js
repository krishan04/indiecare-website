/**
 * IndieCare AI — Core Shared Scripts
 * Provides accessible navigation, scroll reveals, modal dialogues,
 * count-up animations, accordion interactions, reading progress, and form feedback.
 */

document.addEventListener('DOMContentLoaded', () => {
  // 1. Sticky Header Shadow on Scroll
  const header = document.getElementById('site-header');
  if (header) {
    window.addEventListener('scroll', () => {
      header.classList.toggle('scrolled', window.scrollY > 12);
    }, { passive: true });
  }

  // 2. Mobile Navigation Toggle & Drawer
  const menuBtn = document.querySelector('.menu, .menu-toggle');
  const navLinks = document.querySelector('.navlinks');

  function closeNav() {
    if (!navLinks) return;
    navLinks.classList.remove('open');
    if (menuBtn) {
      menuBtn.setAttribute('aria-expanded', 'false');
      menuBtn.classList.remove('is-active');
      if (menuBtn.classList.contains('menu')) {
        menuBtn.textContent = '☰';
      }
    }
    document.querySelectorAll('.has-dropdown').forEach(el => el.classList.remove('dropdown-open'));
  }

  if (menuBtn && navLinks && !menuBtn.dataset.bound) {
    menuBtn.dataset.bound = 'true';
    menuBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      const isOpen = navLinks.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', String(isOpen));
      menuBtn.classList.toggle('is-active', isOpen);
      if (menuBtn.classList.contains('menu')) {
        menuBtn.textContent = isOpen ? '×' : '☰';
      }
    });

    // Universal dropdown toggle (Desktop click-to-latch & Mobile accordion)
    document.querySelectorAll('.has-dropdown > .nav-link').forEach(trigger => {
      trigger.addEventListener('click', (e) => {
        e.preventDefault();
        e.stopPropagation();
        const parent = trigger.closest('.has-dropdown');
        const isDropdownOpen = parent.classList.contains('dropdown-open');
        document.querySelectorAll('.has-dropdown').forEach(d => {
          if (d !== parent) {
            d.classList.remove('dropdown-open');
            const link = d.querySelector('.nav-link');
            if (link) link.setAttribute('aria-expanded', 'false');
          }
        });
        if (isDropdownOpen) {
          parent.classList.remove('dropdown-open');
          trigger.setAttribute('aria-expanded', 'false');
        } else {
          parent.classList.add('dropdown-open');
          trigger.setAttribute('aria-expanded', 'true');
        }
      });
    });

    // Close open dropdowns when clicking anywhere outside
    document.addEventListener('click', (e) => {
      if (!e.target.closest('.has-dropdown')) {
        document.querySelectorAll('.has-dropdown').forEach(d => {
          d.classList.remove('dropdown-open');
          const link = d.querySelector('.nav-link');
          if (link) link.setAttribute('aria-expanded', 'false');
        });
      }
    });

    navLinks.querySelectorAll('a:not([aria-haspopup="true"])').forEach(a => a.addEventListener('click', closeNav));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeNav(); });
    document.addEventListener('click', (e) => {
      if (header && !header.contains(e.target)) closeNav();
    });
  }

  // 3. Scroll Reveal Observer
  const reveals = document.querySelectorAll('.reveal');
  if (reveals.length > 0 && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1 });

    reveals.forEach((el, i) => {
      el.style.transitionDelay = (Math.min(i % 5, 4) * 75) + 'ms';
      observer.observe(el);
    });
  } else {
    reveals.forEach(el => el.classList.add('visible'));
  }

  // 4. Count-up Animation for Metrics
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const metricsGrid = document.getElementById('metrics-grid');
  if (metricsGrid && !prefersReduced && 'IntersectionObserver' in window) {
    const metricObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        entry.target.querySelectorAll('.count-up').forEach(el => {
          const target = parseInt(el.dataset.target, 10);
          const suffix = el.dataset.suffix || '';
          const duration = 1400;
          const start = performance.now();
          function tick(now) {
            const progress = Math.min((now - start) / duration, 1);
            const eased = 1 - Math.pow(1 - progress, 3);
            el.textContent = Math.floor(eased * target).toLocaleString() + suffix;
            if (progress < 1) requestAnimationFrame(tick);
          }
          requestAnimationFrame(tick);
        });
        metricObserver.unobserve(entry.target);
      });
    }, { threshold: 0.3 });
    metricObserver.observe(metricsGrid);
  }

  // 5. Accordion Toggle for FAQs
  const accordions = document.querySelectorAll('.accordion');
  accordions.forEach(acc => {
    acc.querySelectorAll('.accordion-trigger').forEach(trigger => {
      trigger.addEventListener('click', () => {
        const item = trigger.closest('.accordion-item');
        const isActive = item.classList.contains('active');
        
        // Optional single-expand behavior
        acc.querySelectorAll('.accordion-item').forEach(other => {
          if (other !== item) other.classList.remove('active');
        });

        item.classList.toggle('active', !isActive);
      });
    });
  });

  // 6. Generic Modal Helper ([data-modal-open] / [data-modal-close])
  document.querySelectorAll('[data-modal-open]').forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      const modalId = btn.getAttribute('data-modal-open');
      const modal = document.getElementById(modalId);
      if (modal && typeof modal.showModal === 'function') {
        modal.showModal();
        const video = modal.querySelector('video');
        if (video) video.play().catch(() => {});
      }
    });
  });

  document.querySelectorAll('[data-modal-close]').forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      const modal = btn.closest('dialog');
      if (modal && typeof modal.close === 'function') {
        const video = modal.querySelector('video');
        if (video) video.pause();
        modal.close();
      }
    });
  });

  // Close modal when backdrop clicked
  document.querySelectorAll('dialog').forEach(dlg => {
    dlg.addEventListener('click', (e) => {
      if (e.target === dlg) {
        const video = dlg.querySelector('video');
        if (video) video.pause();
        dlg.close();
      }
    });
  });

  // 7. Reading Progress Bar for Articles
  const progressBar = document.getElementById('reading-progress');
  if (progressBar) {
    window.addEventListener('scroll', () => {
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      if (docHeight > 0) {
        const pct = Math.min(100, Math.max(0, (window.scrollY / docHeight) * 100));
        progressBar.style.width = pct + '%';
      }
    }, { passive: true });
  }

  // 8. Contact & Newsletter Forms
  const callbackForms = document.querySelectorAll('#callback-form, .contact-form');
  callbackForms.forEach(form => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const status = form.querySelector('.form-status') || document.createElement('div');
      status.className = 'form-status';
      status.style.color = '#168675';
      status.style.fontWeight = '700';
      status.style.marginTop = '14px';
      status.textContent = 'Thank you! Our team has received your request and will call you back shortly.';
      if (!form.contains(status)) form.appendChild(status);
      form.reset();
    });
  });

  const newsletterForms = document.querySelectorAll('#newsletter, .newsletter-form');
  newsletterForms.forEach(form => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const btn = form.querySelector('button');
      if (btn) {
        const originalText = btn.textContent;
        btn.textContent = 'Subscribed ✓';
        btn.style.background = '#147766';
        setTimeout(() => {
          btn.textContent = originalText;
          btn.style.background = '';
        }, 4000);
      }
      form.reset();
    });
  });

  // 9. Blog Category Filter (on blog page)
  const filterBtns = document.querySelectorAll('.filter-btn');
  const postCards = document.querySelectorAll('.post-card');
  if (filterBtns.length > 0 && postCards.length > 0) {
    filterBtns.forEach(btn => {
      btn.addEventListener('click', () => {
        filterBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const filter = btn.dataset.filter;

        postCards.forEach(card => {
          if (filter === 'all' || card.dataset.category === filter) {
            card.style.display = 'flex';
          } else {
            card.style.display = 'none';
          }
        });
      });
    });
  }
});
