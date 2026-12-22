/* ==========================================================================
   Inam Noor — Portfolio Interactions
   Theme toggle, mobile nav, project filters, modal, copy email, resume print
   ========================================================================== */

(function () {
  const root = document.documentElement;
  const THEME_KEY = 'inam-noor-theme';

  /* ---------- 1. Theme Persistence & Toggle ---------- */
  function getPreferredTheme() {
    const saved = localStorage.getItem(THEME_KEY);
    if (saved === 'light' || saved === 'dark') return saved;
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches
      ? 'dark'
      : 'light';
  }

  function applyTheme(theme) {
    root.setAttribute('data-theme', theme);
    const toggleBtn = document.getElementById('theme-toggle');
    if (toggleBtn) {
      const isDark = theme === 'dark';
      toggleBtn.setAttribute('aria-label', isDark ? 'Switch to light mode' : 'Switch to dark mode');
      toggleBtn.setAttribute('title', isDark ? 'Switch to light mode' : 'Switch to dark mode');
      toggleBtn.innerHTML = isDark
        ? '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="5"/><path d="M12 1v2M12 21v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M1 12h2M21 12h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42"/></svg>'
        : '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>';
    }
  }

  applyTheme(getPreferredTheme());

  document.addEventListener('DOMContentLoaded', () => {
    applyTheme(root.getAttribute('data-theme') || getPreferredTheme());

    const themeBtn = document.getElementById('theme-toggle');
    if (themeBtn) {
      themeBtn.addEventListener('click', () => {
        const current = root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
        const next = current === 'dark' ? 'light' : 'dark';
        localStorage.setItem(THEME_KEY, next);
        applyTheme(next);
      });
    }

    /* ---------- 2. Mobile Navigation Drawer ---------- */
    const navToggle = document.getElementById('nav-toggle');
    const navMenu = document.getElementById('nav-menu');
    if (navToggle && navMenu) {
      navToggle.addEventListener('click', () => {
        const open = navMenu.classList.toggle('open');
        navToggle.setAttribute('aria-expanded', String(open));
      });

      navMenu.querySelectorAll('a').forEach((link) => {
        link.addEventListener('click', () => {
          navMenu.classList.remove('open');
          navToggle.setAttribute('aria-expanded', 'false');
        });
      });
    }

    /* ---------- 3. Toast & Copy-to-Clipboard Email ---------- */
    const toastEl = document.getElementById('toast');
    let toastTimer;

    function showToast(message) {
      if (!toastEl) return;
      toastEl.textContent = message;
      toastEl.classList.add('show');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => {
        toastEl.classList.remove('show');
      }, 2600);
    }

    document.querySelectorAll('[data-copy-email]').forEach((btn) => {
      btn.addEventListener('click', async () => {
        const email = btn.getAttribute('data-copy-email') || 'inamiiartistary@gmail.com';
        try {
          await navigator.clipboard.writeText(email);
          showToast(`Copied ${email} to clipboard!`);
        } catch {
          // Fallback for non-HTTPS local file previews
          const tmp = document.createElement('input');
          tmp.value = email;
          document.body.appendChild(tmp);
          tmp.select();
          document.execCommand('copy');
          document.body.removeChild(tmp);
          showToast(`Copied ${email} to clipboard!`);
        }
      });
    });

    /* ---------- 4. Scroll Progress, Staggered Reveal, Hero Spotlight, Tilt & Counters ---------- */
    const prefersReducedMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    // Top tricolor scroll progress bar
    const progressEl = document.createElement('div');
    progressEl.className = 'scroll-progress';
    progressEl.setAttribute('aria-hidden', 'true');
    document.body.prepend(progressEl);

    function updateScrollProgress() {
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const pct = docHeight > 0 ? Math.min(100, (window.scrollY / docHeight) * 100) : 0;
      progressEl.style.width = `${pct.toFixed(2)}%`;
    }
    window.addEventListener('scroll', updateScrollProgress, { passive: true });
    updateScrollProgress();

    // Hero interactive cursor glow
    const heroEl = document.querySelector('.hero');
    if (heroEl && !prefersReducedMotion) {
      heroEl.addEventListener('pointermove', (e) => {
        const rect = heroEl.getBoundingClientRect();
        const x = ((e.clientX - rect.left) / rect.width) * 100;
        const y = ((e.clientY - rect.top) / rect.height) * 100;
        heroEl.style.setProperty('--mx', `${x.toFixed(1)}%`);
        heroEl.style.setProperty('--my', `${y.toFixed(1)}%`);
      });
    }

    // Subtle 3D tilt on cards (desktop fine pointers only)
    if (!prefersReducedMotion && window.matchMedia('(pointer: fine)').matches) {
      document.querySelectorAll('.pillar-card, .project-card').forEach((card) => {
        card.classList.add('tilt-card');
        card.addEventListener('pointermove', (e) => {
          const rect = card.getBoundingClientRect();
          const px = (e.clientX - rect.left) / rect.width - 0.5;
          const py = (e.clientY - rect.top) / rect.height - 0.5;
          const rx = (-py * 5).toFixed(2);
          const ry = (px * 5).toFixed(2);
          card.style.transform = `perspective(900px) rotateX(${rx}deg) rotateY(${ry}deg) translateY(-4px)`;
        });
        card.addEventListener('pointerleave', () => {
          card.style.transform = '';
        });
      });
    }

    // Staggered scroll reveal
    const revealEls = document.querySelectorAll('.reveal');
    if ('IntersectionObserver' in window && revealEls.length && !prefersReducedMotion) {
      const io = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              const siblings = entry.target.parentElement
                ? Array.from(entry.target.parentElement.children).filter((c) => c.classList.contains('reveal'))
                : [];
              const idx = Math.max(0, siblings.indexOf(entry.target));
              entry.target.style.transitionDelay = `${Math.min(idx * 75, 300)}ms`;
              entry.target.classList.add('visible');
              io.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.1 }
      );
      revealEls.forEach((el) => io.observe(el));
    } else {
      revealEls.forEach((el) => el.classList.add('visible'));
    }

    // Animated stat counters
    const statEls = document.querySelectorAll('.stat-value[data-count]');
    if (statEls.length) {
      const animateCount = (el) => {
        const target = parseInt(el.getAttribute('data-count') || '0', 10);
        const suffix = el.getAttribute('data-suffix') || '';
        if (prefersReducedMotion || target <= 0) {
          el.textContent = `${target}${suffix}`;
          return;
        }
        const duration = 900;
        const start = performance.now();
        const tick = (now) => {
          const t = Math.min(1, (now - start) / duration);
          const eased = 1 - Math.pow(1 - t, 3);
          el.textContent = `${Math.round(target * eased)}${suffix}`;
          if (t < 1) requestAnimationFrame(tick);
        };
        requestAnimationFrame(tick);
      };

      if ('IntersectionObserver' in window) {
        const statIo = new IntersectionObserver(
          (entries) => {
            entries.forEach((entry) => {
              if (entry.isIntersecting) {
                animateCount(entry.target);
                statIo.unobserve(entry.target);
              }
            });
          },
          { threshold: 0.35 }
        );
        statEls.forEach((el) => statIo.observe(el));
      } else {
        statEls.forEach(animateCount);
      }
    }

    /* ---------- 5. Projects Filtering (Category + Design Sub-Categories) ---------- */
    const filterButtons = document.querySelectorAll('.filter-btn');
    const subfilterRow = document.getElementById('subfilter-row');
    const subfilterButtons = document.querySelectorAll('.subfilter-btn');
    const projectCards = document.querySelectorAll('.project-card[data-category]');
    const filterCount = document.getElementById('filter-count');

    let currentCategory = 'all';
    let currentSub = 'all';

    function updateCards() {
      if (!projectCards.length) return;
      let visible = 0;

      projectCards.forEach((card) => {
        const cat = card.getAttribute('data-category');
        const sub = card.getAttribute('data-subcat') || '';
        const catMatch = currentCategory === 'all' || cat === currentCategory;
        const subMatch =
          currentSub === 'all' ||
          (cat === 'design' && sub === currentSub);

        const show = catMatch && subMatch;
        card.classList.toggle('is-hidden', !show);
        if (show) visible += 1;
      });

      filterButtons.forEach((btn) => {
        const isActive = btn.getAttribute('data-filter') === currentCategory;
        btn.classList.toggle('active', isActive);
        btn.setAttribute('aria-pressed', String(isActive));
      });

      if (subfilterRow) {
        const showSub = currentCategory === 'all' || currentCategory === 'design';
        subfilterRow.classList.toggle('is-hidden', !showSub);
      }

      subfilterButtons.forEach((btn) => {
        const isActive = btn.getAttribute('data-subfilter') === currentSub;
        btn.classList.toggle('active', isActive);
        btn.setAttribute('aria-pressed', String(isActive));
      });

      if (filterCount) {
        filterCount.textContent = `Showing ${visible} ${visible === 1 ? 'project' : 'projects'}`;
      }
    }

    if (filterButtons.length && projectCards.length) {
      filterButtons.forEach((btn) => {
        btn.addEventListener('click', () => {
          currentCategory = btn.getAttribute('data-filter') || 'all';
          if (currentCategory === 'code') currentSub = 'all';
          updateCards();
        });
      });

      subfilterButtons.forEach((btn) => {
        btn.addEventListener('click', () => {
          currentSub = btn.getAttribute('data-subfilter') || 'all';
          if (currentSub !== 'all' && currentCategory === 'code') {
            currentCategory = 'design';
          }
          updateCards();
        });
      });

      const params = new URLSearchParams(window.location.search);
      const initialCat = params.get('category');
      const initialSub = params.get('sub');
      if (initialCat && ['all', 'design', 'code'].includes(initialCat)) {
        currentCategory = initialCat;
      }
      if (initialSub && ['all', 'branding', 'book-covers', 'movie-posters', 'social-media'].includes(initialSub)) {
        currentSub = initialSub;
        if (initialSub !== 'all') currentCategory = 'design';
      }
      updateCards();
    }

    /* ---------- 6. Project Detail Modal (with Mockup Gallery & Code Viewer) ---------- */
    const modal = document.getElementById('project-modal');
    if (modal) {
      const modalTitle = document.getElementById('modal-title');
      const modalCategory = document.getElementById('modal-category');
      const modalYear = document.getElementById('modal-year');
      const modalStatus = document.getElementById('modal-status');
      const modalDesc = document.getElementById('modal-desc');
      const modalTools = document.getElementById('modal-tools');
      const modalRole = document.getElementById('modal-role');
      const modalLink = document.getElementById('modal-link');
      const modalPreview = document.getElementById('modal-preview');
      const modalGallery = document.getElementById('modal-gallery');
      const modalStageImg = document.getElementById('modal-stage-img');
      const modalThumbs = document.getElementById('modal-thumbs');
      const modalCodeWrap = document.getElementById('modal-code-wrap');
      const modalCodeFilename = document.getElementById('modal-code-filename');
      const modalCodePre = document.getElementById('modal-code-pre');
      const modalCopyCodeBtn = document.getElementById('modal-copy-code');
      const closeBtn = document.getElementById('modal-close');
      let currentCodeText = '';

      if (modalCopyCodeBtn) {
        modalCopyCodeBtn.addEventListener('click', async () => {
          if (!currentCodeText) return;
          try {
            await navigator.clipboard.writeText(currentCodeText);
            showToast('Code copied to clipboard!');
          } catch {
            showToast('Unable to copy automatically — select text to copy.');
          }
        });
      }

      document.querySelectorAll('[data-preview-pending="true"]').forEach((btn) => {
        btn.addEventListener('click', (e) => {
          if (btn.getAttribute('data-preview-pending') === 'true') {
            e.preventDefault();
            showToast('Live preview link pending — paste your Vercel URL to activate!');
          }
        });
      });

      async function openModal(card) {
        const title = card.getAttribute('data-title') || '';
        const cat = card.getAttribute('data-category-label') || '';
        const year = card.getAttribute('data-year') || '';
        const status = card.getAttribute('data-status') || '';
        const desc = card.getAttribute('data-details') || '';
        const tools = (card.getAttribute('data-tools') || '').split(',').map((t) => t.trim()).filter(Boolean);
        const role = card.getAttribute('data-role') || '';
        const link = card.getAttribute('data-link') || '';
        const linkText = card.getAttribute('data-link-label') || 'View Profile';
        const previewUrl = card.getAttribute('data-preview-url') || '';
        const previewPending = card.getAttribute('data-preview-pending') === 'true';
        const galleryRaw = card.getAttribute('data-gallery') || '';
        const codeId = card.getAttribute('data-code-id') || '';
        const codeSrc = card.getAttribute('data-code-src') || '';
        const codeFilename = card.getAttribute('data-filename') || 'script.py';

        modalTitle.textContent = title;
        modalCategory.textContent = cat;
        modalYear.textContent = year;
        modalDesc.textContent = desc;
        modalRole.textContent = role;

        if (modalStatus) {
          if (status === 'coming-soon') {
            modalStatus.textContent = 'Coming Soon';
            modalStatus.style.display = 'inline-flex';
          } else {
            modalStatus.style.display = 'none';
          }
        }

        // Mockup Gallery
        if (modalGallery && modalStageImg && modalThumbs) {
          const images = galleryRaw.split('|').map((s) => s.trim()).filter(Boolean);
          if (images.length) {
            modalGallery.style.display = 'block';
            modalStageImg.src = encodeURI(images[0]);
            modalStageImg.alt = `${title} mockup preview`;
            modalThumbs.innerHTML = '';

            images.forEach((src, idx) => {
              const btn = document.createElement('button');
              btn.type = 'button';
              btn.className = `modal-thumb${idx === 0 ? ' active' : ''}`;
              btn.setAttribute('aria-label', `Preview ${title} mockup ${idx + 1}`);
              const img = document.createElement('img');
              img.src = encodeURI(src);
              img.alt = `${title} mockup ${idx + 1}`;
              img.loading = 'lazy';
              btn.appendChild(img);

              btn.addEventListener('click', () => {
                modalStageImg.src = encodeURI(src);
                modalThumbs.querySelectorAll('.modal-thumb').forEach((t) => t.classList.remove('active'));
                btn.classList.add('active');
              });

              modalThumbs.appendChild(btn);
            });
          } else {
            modalGallery.style.display = 'none';
            modalThumbs.innerHTML = '';
          }
        }

        // Source Code Viewer (prefers live fetch of /code/*.py, falls back to inline script)
        if (modalCodeWrap && modalCodePre && modalCodeFilename) {
          const codeEl = codeId ? document.getElementById(codeId) : null;
          if (codeSrc || codeEl) {
            modalCodeFilename.textContent = codeFilename;
            modalCodeWrap.style.display = 'block';
            let loaded = '';
            if (codeSrc && window.location.protocol !== 'file:') {
              try {
                const res = await fetch(encodeURI(codeSrc));
                if (res.ok) loaded = await res.text();
              } catch {
                // fallback to inline snippet
              }
            }
            if (!loaded && codeEl) {
              loaded = codeEl.textContent;
            }
            currentCodeText = loaded.replace(/^\n+|\n+$/g, '');
            modalCodePre.textContent = currentCodeText;
          } else {
            currentCodeText = '';
            modalCodeWrap.style.display = 'none';
          }
        }

        modalTools.innerHTML = '';
        tools.forEach((t) => {
          const span = document.createElement('span');
          span.className = 'tag tag-neutral';
          span.textContent = t;
          modalTools.appendChild(span);
        });

        if (modalPreview) {
          if (previewUrl) {
            modalPreview.href = previewUrl;
            modalPreview.removeAttribute('data-preview-pending');
            modalPreview.style.display = 'inline-flex';
          } else if (previewPending) {
            modalPreview.href = '#preview-pending';
            modalPreview.setAttribute('data-preview-pending', 'true');
            modalPreview.style.display = 'inline-flex';
          } else {
            modalPreview.style.display = 'none';
          }
        }

        if (link && status !== 'coming-soon') {
          modalLink.href = link;
          modalLink.textContent = linkText;
          modalLink.style.display = 'inline-flex';
        } else {
          modalLink.style.display = 'none';
        }

        modal.classList.add('open');
        modal.setAttribute('aria-hidden', 'false');
        if (closeBtn) closeBtn.focus();
      }

      function closeModal() {
        modal.classList.remove('open');
        modal.setAttribute('aria-hidden', 'true');
      }

      document.querySelectorAll('[data-open-project]').forEach((btn) => {
        btn.addEventListener('click', () => {
          const card = btn.closest('.project-card');
          if (card) openModal(card);
        });
      });

      if (closeBtn) closeBtn.addEventListener('click', closeModal);
      modal.addEventListener('click', (e) => {
        if (e.target === modal) closeModal();
      });
      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && modal.classList.contains('open')) {
          closeModal();
        }
      });
    }

    /* ---------- 7. Resume Print / Save as PDF ---------- */
    const printBtn = document.getElementById('print-resume-btn');
    if (printBtn) {
      printBtn.addEventListener('click', () => {
        window.print();
      });
    }

    /* ---------- 8. Contact Form Handler ---------- */
    const contactForm = document.getElementById('contact-form');
    const formStatus = document.getElementById('form-status');
    if (contactForm && formStatus) {
      contactForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const name = (document.getElementById('contact-name')?.value || '').trim();
        const email = (document.getElementById('contact-email')?.value || '').trim();
        const topic = (document.getElementById('contact-topic')?.value || 'General Inquiry').trim();
        const message = (document.getElementById('contact-message')?.value || '').trim();

        if (!name || !email || !message) {
          showToast('Please fill in your name, email, and message.');
          return;
        }

        const subject = encodeURIComponent(`[Portfolio] ${topic} — from ${name}`);
        const body = encodeURIComponent(
          `Hi Inam,\n\nMy name is ${name} (${email}).\nTopic: ${topic}\n\n${message}`
        );
        const mailtoUrl = `mailto:inamiiartistary@gmail.com?subject=${subject}&body=${body}`;

        formStatus.className = 'form-status show success';
        formStatus.innerHTML = `Thanks, <strong>${escapeHtml(name)}</strong>! Your email app should open with your message pre-filled. If it didn't open automatically, <a href="${mailtoUrl}" style="text-decoration:underline;font-weight:700;">click here to send via email</a> or copy <code>inamiiartistary@gmail.com</code>.`;
        showToast('Drafting email to Inam...');
        window.location.href = mailtoUrl;
      });
    }
  });

  function escapeHtml(str) {
    return str
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }
})();
