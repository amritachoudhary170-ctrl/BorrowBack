/* BorrowBack — UI-only Vanilla JavaScript (no backend, fetch, or storage) */
document.addEventListener('DOMContentLoaded', () => {
  // 1. Mobile navigation toggle
  const navToggle = document.querySelector('[data-nav-toggle]');
  const navLinks = document.querySelector('[data-nav-links]');
  if (navToggle && navLinks) {
    navToggle.addEventListener('click', () => {
      const isOpen = navLinks.classList.toggle('open');
      navToggle.setAttribute('aria-expanded', String(isOpen));
    });
  }

  // 2. Modal open / close (button, backdrop click, Escape key)
  document.querySelectorAll('[data-modal-open]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const target = document.getElementById(btn.getAttribute('data-modal-open'));
      if (target) target.classList.add('open');
    });
  });

  const closeModal = (modal) => {
    if (modal) modal.classList.remove('open');
  };

  document.querySelectorAll('[data-modal-close]').forEach((btn) => {
    btn.addEventListener('click', () => closeModal(btn.closest('.modal-backdrop')));
  });

  document.querySelectorAll('.modal-backdrop').forEach((backdrop) => {
    backdrop.addEventListener('click', (e) => {
      if (e.target === backdrop) closeModal(backdrop);
    });
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      document.querySelectorAll('.modal-backdrop.open').forEach(closeModal);
    }
  });

  // 3. Password visibility toggle
  document.querySelectorAll('[data-toggle-password]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const input = document.getElementById(btn.getAttribute('data-toggle-password'));
      if (!input) return;
      const isHidden = input.type === 'password';
      input.type = isHidden ? 'text' : 'password';
      btn.textContent = isHidden ? 'Hide' : 'Show';
      btn.setAttribute('aria-pressed', String(isHidden));
    });
  });

  // 4. Image preview before upload (UI-only)
  document.querySelectorAll('[data-image-input]').forEach((input) => {
    input.addEventListener('change', () => {
      const preview = document.getElementById(input.getAttribute('data-image-input'));
      const file = input.files && input.files[0];
      if (!preview || !file) return;
      const reader = new FileReader();
      reader.onload = (ev) => {
        preview.src = ev.target.result;
        preview.hidden = false;
      };
      reader.readAsDataURL(file);
    });
  });

  // 5. Client-side visual validation & preview notices
  document.querySelectorAll('form[data-preview-form]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const errorBox = form.querySelector('[data-form-error]');
      const noticeBox = form.querySelector('[data-form-notice]');
      const invalid = Array.from(form.querySelectorAll('[required]')).some((el) => !el.value.trim());

      if (invalid) {
        if (errorBox) errorBox.hidden = false;
        if (noticeBox) noticeBox.hidden = true;
      } else {
        if (errorBox) errorBox.hidden = true;
        if (noticeBox) noticeBox.hidden = false;
      }
    });
  });

  // 6. Notification dismiss behavior (shows empty state when all dismissed)
  document.querySelectorAll('[data-dismiss-notification]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const card = btn.closest('[data-notification-item]');
      if (card) card.remove();
      const list = document.querySelector('[data-notification-list]');
      const empty = document.querySelector('[data-notification-empty]');
      if (list && empty && list.querySelectorAll('[data-notification-item]').length === 0) {
        empty.hidden = false;
      }
    });
  });

  // 7. Tabs for static demo content
  document.querySelectorAll('[data-tab-target]').forEach((tab) => {
    tab.addEventListener('click', () => {
      const group = tab.closest('[data-tabs-root]');
      if (!group) return;
      group.querySelectorAll('[data-tab-target]').forEach((t) => t.classList.remove('active'));
      tab.classList.add('active');
      const targetId = tab.getAttribute('data-tab-target');
      group.querySelectorAll('[data-tab-panel]').forEach((panel) => {
        panel.hidden = panel.id !== targetId;
      });
    });
  });

  // 8. Static demo search & category filter on explore page
  const filterForm = document.querySelector('[data-filter-form]');
  if (filterForm) {
    const applyFilter = () => {
      const q = (filterForm.querySelector('[name="q"]')?.value || '').trim().toLowerCase();
      const cat = filterForm.querySelector('[name="category"]')?.value || '';
      const cards = document.querySelectorAll('[data-item-card]');
      let visible = 0;
      cards.forEach((card) => {
        const text = card.textContent.toLowerCase();
        const cardCat = card.getAttribute('data-category') || '';
        const match = (!q || text.includes(q)) && (!cat || cardCat === cat);
        card.hidden = !match;
        if (match) visible += 1;
      });
      const emptyBox = document.querySelector('[data-explore-empty]');
      if (emptyBox) emptyBox.hidden = visible > 0;
    };
    filterForm.addEventListener('input', applyFilter);
    filterForm.addEventListener('submit', (e) => {
      e.preventDefault();
      applyFilter();
    });
  }
});
