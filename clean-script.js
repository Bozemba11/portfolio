(function() {
  'use strict';

  /* ---------- Theme switcher ---------- */
  var themeButtons = document.querySelectorAll('[data-set-theme]');

  function applyTheme(t, save) {
    document.documentElement.setAttribute('data-theme', t);
    themeButtons.forEach(function(b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-set-theme') === t ? 'true' : 'false');
    });
    if (save) {
      try { localStorage.setItem('pt-theme', t); } catch (e) {}
    }
  }

  // Restore saved theme or default to light
  var savedTheme = localStorage.getItem('pt-theme');
  var initialTheme = savedTheme || document.documentElement.getAttribute('data-theme') || 'light';
  applyTheme(initialTheme, false);

  themeButtons.forEach(function(b) {
    b.addEventListener('click', function() {
      applyTheme(b.getAttribute('data-set-theme'), true);
    });
  });

  /* ---------- Reveal on scroll ---------- */
  function initReveals() {
    if (!('IntersectionObserver' in window)) {
      document.querySelectorAll('.reveal').forEach(function(el) {
        el.classList.add('in-view');
      });
      return;
    }
    var observer = new IntersectionObserver(function(entries) {
      entries.forEach(function(entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in-view');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1 });

    document.querySelectorAll('.reveal').forEach(function(el) {
      observer.observe(el);
    });
  }

  /* ---------- Reading progress bar ---------- */
  function initProgress() {
    var progressBar = document.getElementById('progress');
    if (!progressBar) return;
    window.addEventListener('scroll', function() {
      var winScroll = document.body.scrollTop || document.documentElement.scrollTop;
      var height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      progressBar.style.width = height ? (winScroll / height) * 100 + '%' : '0%';
    });
  }

  /* ---------- Clipboard copy ---------- */
  function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(function() {
      showToast('Copied to clipboard');
    }).catch(function() {
      var textarea = document.createElement('textarea');
      textarea.value = text;
      textarea.style.position = 'fixed';
      textarea.style.opacity = 0;
      document.body.appendChild(textarea);
      textarea.select();
      try {
        document.execCommand('copy');
        showToast('Copied to clipboard');
      } catch (e) {
        showToast('Copy failed');
      }
      document.body.removeChild(textarea);
    });
  }

  function showToast(message) {
    var existing = document.querySelector('.toast');
    if (existing) existing.remove();

    var toast = document.createElement('div');
    toast.className = 'toast';
    toast.textContent = message;
    toast.style.cssText = 'position:fixed;top:2rem;left:50%;transform:translateX(-50%);background:var(--ink);color:var(--bg);padding:.6rem 1.2rem;border-radius:999px;font-family:"Space Mono",monospace;font-size:12px;z-index:200;opacity:0;transition:opacity .3s;pointer-events:none';
    document.body.appendChild(toast);
    requestAnimationFrame(function() { toast.style.opacity = 1; });
    setTimeout(function() {
      toast.style.opacity = 0;
      setTimeout(function() { toast.remove(); }, 300);
    }, 1500);
  }

  document.querySelectorAll('.copy-btn').forEach(function(btn) {
    btn.addEventListener('click', function() {
      var target = this.getAttribute('data-target');
      var textMap = {
        'email': 'Tarimoprisca99@gmail.com',
        'phone': '+255 748 547 864',
        'whatsapp': 'https://wa.me/255748547864'
      };
      copyToClipboard(textMap[target]);
    });
  });

  /* ---------- Case study modal ---------- */
  var modal = document.getElementById('case-modal');
  var closeBtn = modal ? modal.querySelector('.close-modal') : null;
  var modalTitle = document.getElementById('modal-title');
  var modalSummary = document.getElementById('modal-summary');
  var modalLink = document.getElementById('modal-link');

  function openModal(title, summary, link) {
    if (!modal) return;
    if (modalTitle) modalTitle.textContent = title;
    if (modalSummary) modalSummary.textContent = summary;
    if (modalLink && link) modalLink.href = link;
    modal.classList.remove('hidden');
    modal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }

  function closeModal() {
    if (!modal) return;
    modal.classList.add('hidden');
    modal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  if (closeBtn) {
    closeBtn.addEventListener('click', closeModal);
  }
  if (modal) {
    modal.addEventListener('click', function(e) {
      if (e.target === modal) closeModal();
    });
    modal.addEventListener('keydown', function(e) {
      if (e.key === 'Escape') closeModal();
    });
  }

  document.querySelectorAll('.work-card').forEach(function(card) {
    card.addEventListener('click', function() {
      var titleEl = card.querySelector('h3');
      var summaryEl = card.querySelector('.summary');
      openModal(
        titleEl ? titleEl.textContent : '',
        summaryEl ? summaryEl.textContent : '',
        '#'
      );
    });
  });

  /* ---------- Sticky header offset ---------- */
  function setHeadOffset() {
    var head = document.querySelector('.site-head');
    if (!head) return;
    document.documentElement.style.setProperty('--head-h', head.offsetHeight + 'px');
  }
  setHeadOffset();
  window.addEventListener('resize', setHeadOffset);

  /* ---------- Initialize ---------- */
  initReveals();
  initProgress();

})();