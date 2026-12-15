/* BorrowBack — UI-only Vanilla JavaScript (no backend/localStorage logic) */
document.addEventListener('DOMContentLoaded', () => {
  // Mobile navigation toggle
  const navToggle = document.querySelector('[data-nav-toggle]');
  const navLinks = document.querySelector('[data-nav-links]');
  if (navToggle && navLinks) {
    navToggle.addEventListener('click', () => {
      const isOpen = navLinks.classList.toggle('open');
      navToggle.setAttribute('aria-expanded', String(isOpen));
    });
  }

  // Modal open/close helpers for static UI previews
  document.querySelectorAll('[data-modal-open]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const target = document.getElementById(btn.getAttribute('data-modal-open'));
      if (target) target.classList.add('open');
    });
  });
  document.querySelectorAll('[data-modal-close]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const modal = btn.closest('.modal-backdrop');
      if (modal) modal.classList.remove('open');
    });
  });

  // Prevent real form submission in static preview mode
  document.querySelectorAll('form[data-preview-form]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const notice = form.querySelector('[data-form-notice]');
      if (notice) notice.hidden = false;
    });
  });
});
