document.addEventListener('DOMContentLoaded', () => {
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.getElementById('main-nav');

  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });

    nav.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => {
        if (link.closest('.has-dropdown') && window.innerWidth <= 920) return;
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // Mobile dropdown toggle
  document.querySelectorAll('.has-dropdown > a').forEach(link => {
    link.addEventListener('click', (e) => {
      if (window.innerWidth <= 920) {
        e.preventDefault();
        link.closest('.has-dropdown').classList.toggle('open-dropdown');
      }
    });
  });

  // FAQ accordion
  document.querySelectorAll('.faq-question').forEach(btn => {
    btn.addEventListener('click', () => {
      const item = btn.closest('.faq-item');
      const wasOpen = item.classList.contains('open');
      item.parentElement.querySelectorAll('.faq-item').forEach(i => i.classList.remove('open'));
      if (!wasOpen) item.classList.add('open');
    });
  });

  // Contact / quote forms
  document.querySelectorAll('form[data-quote-form]').forEach(form => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const confirmation = document.getElementById(form.dataset.confirmTarget);
      if (confirmation) {
        confirmation.classList.add('visible');
        confirmation.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
      form.reset();
    });
  });

  // Product image gallery
  const mainImg = document.getElementById('gallery-main-img');
  document.querySelectorAll('.gallery-thumb').forEach(thumbBtn => {
    thumbBtn.addEventListener('click', () => {
      if (!mainImg) return;
      mainImg.src = thumbBtn.dataset.src;
      document.querySelectorAll('.gallery-thumb').forEach(b => b.classList.remove('active'));
      thumbBtn.classList.add('active');
    });
  });
});
