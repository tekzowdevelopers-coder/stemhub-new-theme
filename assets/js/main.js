(function () {
  // sticky header shadow
  var header = document.querySelector('.site-header');
  var onScroll = function () { header && header.classList.toggle('is-scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // mobile menu
  var burger = document.querySelector('.burger');
  if (burger) burger.addEventListener('click', function () {
    var open = document.body.classList.toggle('nav-open');
    burger.setAttribute('aria-expanded', open);
  });

  // dropdown toggle (click for touch / keyboard)
  document.querySelectorAll('.has-dd > button').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var li = btn.parentElement;
      var open = li.classList.toggle('open');
      btn.setAttribute('aria-expanded', open);
    });
  });
  document.addEventListener('click', function (e) {
    document.querySelectorAll('.has-dd.open').forEach(function (li) {
      if (!li.contains(e.target)) { li.classList.remove('open'); li.querySelector('button').setAttribute('aria-expanded', 'false'); }
    });
  });

  // grade guide tabs
  document.querySelectorAll('[data-tabs]').forEach(function (root) {
    var tabs = root.querySelectorAll('[role="tab"]');
    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () { select(i); });
      tab.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowDown' || e.key === 'ArrowRight') { e.preventDefault(); select((i + 1) % tabs.length, true); }
        if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') { e.preventDefault(); select((i - 1 + tabs.length) % tabs.length, true); }
      });
    });
    function select(n, focus) {
      tabs.forEach(function (t, i) {
        var on = i === n;
        t.setAttribute('aria-selected', on);
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) tabs[n].focus();
    }
  });

  // reveal on scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else { items.forEach(function (el) { el.classList.add('in'); }); }

  // count-up numbers
  document.querySelectorAll('[data-count]').forEach(function (el) {
    var target = parseInt(el.getAttribute('data-count'), 10), suffix = el.getAttribute('data-suffix') || '';
    var run = function () {
      var start = null;
      var step = function (t) {
        if (!start) start = t;
        var p = Math.min((t - start) / 1200, 1);
        el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3))) + suffix;
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };
    if ('IntersectionObserver' in window) {
      var o = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { run(); o.disconnect(); } });
      o.observe(el);
    } else { el.textContent = target + suffix; }
  });

  // forms -> existing PHP mail handlers (school-mail.php / student-mail.php)
  document.querySelectorAll('form[data-endpoint]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = form.querySelector('[type="submit"]');
      var label = btn.innerHTML;
      btn.disabled = true; btn.textContent = 'Sending…';
      fetch(form.getAttribute('data-endpoint'), { method: 'POST', body: new FormData(form) })
        .then(function (r) { return r.text(); })
        .then(function (t) {
          if (t.trim() === 'success') { showModal('modal-ok'); form.reset(); }
          else { showModal('modal-err'); }
        })
        .catch(function () { showModal('modal-err'); })
        .finally(function () { btn.disabled = false; btn.innerHTML = label; });
    });
  });
  function showModal(id) { var m = document.getElementById(id); if (m) { m.classList.add('show'); m.querySelector('button').focus(); } }
  document.querySelectorAll('.modal').forEach(function (m) {
    m.addEventListener('click', function (e) { if (e.target === m || e.target.closest('[data-close]')) m.classList.remove('show'); });
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') document.querySelectorAll('.modal.show').forEach(function (m) { m.classList.remove('show'); }); });

  // ---------- floating gift + scratch card ----------
  // Edit the offers here. One is picked at random per visitor and remembered.
  var GIFT_PRIZES = [
    { title: '5% OFF', sub: 'on our 6-month certified Robotics course', msg: '5% OFF on the 6-month certified Robotics course' },
    { title: '3 FREE', sub: 'Robotics classes for your child', msg: '3 FREE Robotics classes' }
  ];
  var GIFT_KEY = 'stemhub_gift_v1';
  var giftBtn = document.getElementById('gift-btn');
  var giftModal = document.getElementById('gift-modal');
  if (giftBtn && giftModal) {
    var scratch = document.getElementById('scratch');
    var canvas = document.getElementById('scratch-canvas');
    var ctx = canvas.getContext('2d');
    var saved = null;
    try { saved = JSON.parse(localStorage.getItem(GIFT_KEY) || 'null'); } catch (e) {}
    var prizeIndex = saved && GIFT_PRIZES[saved.i] ? saved.i : Math.floor(Math.random() * GIFT_PRIZES.length);
    var prize = GIFT_PRIZES[prizeIndex];
    var revealed = !!(saved && saved.r);
    var drawn = false, scratching = false, lastCheck = 0;

    document.getElementById('prize-title').textContent = prize.title;
    document.getElementById('prize-sub').textContent = prize.sub;
    var claim = document.getElementById('gift-claim');
    claim.href = 'https://wa.me/919345895217?text=' + encodeURIComponent(
      "Hi Tekzow STEMHub! I scratched the gift card on your website and won " + prize.msg + ". I'd like to book a class for my child.");
    if (revealed) giftBtn.classList.add('is-claimed');

    function save() { try { localStorage.setItem(GIFT_KEY, JSON.stringify({ i: prizeIndex, r: revealed })); } catch (e) {} }

    function paintCover() {
      var r = scratch.getBoundingClientRect(), dpr = window.devicePixelRatio || 1;
      canvas.width = r.width * dpr; canvas.height = r.height * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var g = ctx.createLinearGradient(0, 0, r.width, r.height);
      g.addColorStop(0, '#3c6cb4'); g.addColorStop(.55, '#2f9ad8'); g.addColorStop(1, '#24c0f0');
      ctx.globalCompositeOperation = 'source-over';
      ctx.fillStyle = g; ctx.fillRect(0, 0, r.width, r.height);
      // sparkle pattern
      ctx.fillStyle = 'rgba(255,255,255,.22)';
      for (var i = 0; i < 40; i++) {
        var x = (i * 73) % r.width, y = (i * 47) % r.height;
        ctx.beginPath(); ctx.arc(x, y, (i % 3) + 1.5, 0, Math.PI * 2); ctx.fill();
      }
      ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.font = '800 26px "Bricolage Grotesque", sans-serif';
      ctx.fillText('SCRATCH HERE', r.width / 2, r.height / 2 - 10);
      ctx.font = '600 14px "Plus Jakarta Sans", sans-serif';
      ctx.fillText('Rub with your finger or mouse', r.width / 2, r.height / 2 + 20);
      drawn = true;
    }
    function pos(e) {
      var r = canvas.getBoundingClientRect();
      return { x: e.clientX - r.left, y: e.clientY - r.top };
    }
    var last = null;
    function scratchAt(p) {
      ctx.globalCompositeOperation = 'destination-out';
      ctx.lineWidth = 46; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      ctx.beginPath();
      if (last) { ctx.moveTo(last.x, last.y); ctx.lineTo(p.x, p.y); ctx.stroke(); }
      else { ctx.arc(p.x, p.y, 23, 0, Math.PI * 2); ctx.fill(); }
      last = p;
    }
    function percentCleared() {
      var d = ctx.getImageData(0, 0, canvas.width, canvas.height).data, clear = 0, step = 32;
      for (var i = 3; i < d.length; i += 4 * step) if (d[i] === 0) clear++;
      return clear / (d.length / (4 * step));
    }
    function confetti() {
      var colors = ['#24c0f0', '#2f6fc0', '#ffc83d', '#0c183c', '#1fa855', '#ff4d5e'];
      for (var i = 0; i < 70; i++) {
        var c = document.createElement('span');
        c.className = 'confetti';
        c.style.left = Math.random() * 100 + 'vw';
        c.style.background = colors[i % colors.length];
        c.style.setProperty('--dx', (Math.random() * 200 - 100) + 'px');
        c.style.setProperty('--rot', (Math.random() * 900 - 450) + 'deg');
        c.style.animationDuration = (1.8 + Math.random() * 1.6) + 's';
        c.style.animationDelay = Math.random() * .3 + 's';
        document.body.appendChild(c);
        setTimeout(function (el) { el.remove(); }, 4000, c);
      }
    }
    function reveal(celebrate) {
      if (scratch.classList.contains('revealed')) return;
      scratch.classList.add('revealed');
      document.getElementById('gift-actions').hidden = false;
      document.getElementById('gift-reveal').hidden = true;
      document.getElementById('gift-hint').textContent = 'Congratulations! Claim it before seats fill up.';
      if (celebrate) confetti();
      revealed = true; save();
      giftBtn.classList.add('is-claimed');
    }

    canvas.addEventListener('pointerdown', function (e) { scratching = true; last = null; canvas.setPointerCapture(e.pointerId); scratchAt(pos(e)); });
    canvas.addEventListener('pointermove', function (e) {
      if (!scratching) return;
      scratchAt(pos(e));
      var now = Date.now();
      if (now - lastCheck > 120) { lastCheck = now; if (percentCleared() > .45) reveal(true); }
    });
    ['pointerup', 'pointercancel'].forEach(function (t) {
      canvas.addEventListener(t, function () { if (!scratching) return; scratching = false; last = null; if (percentCleared() > .45) reveal(true); });
    });
    document.getElementById('gift-reveal').addEventListener('click', function () { reveal(true); });

    giftBtn.addEventListener('click', function () {
      giftModal.classList.add('show');
      if (revealed) { reveal(false); }
      else if (!drawn) { requestAnimationFrame(paintCover); }
      giftModal.querySelector('.gift-x').focus();
    });
  }

  // ---------- demo booking pop-up ----------
  var demoModal = document.getElementById('demo-modal');
  if (demoModal) {
    var demoForm = document.getElementById('demo-form');
    var demoDone = document.getElementById('demo-done');
    var demoErr = document.getElementById('demo-error');
    var offerBox = document.getElementById('demo-offer');
    var lastTrigger = null;

    function wonOffer() {
      try { var g = JSON.parse(localStorage.getItem('stemhub_gift_v1') || 'null'); if (g && g.r && GIFT_PRIZES[g.i]) return GIFT_PRIZES[g.i].msg; } catch (e) {}
      return '';
    }
    function openDemo(trigger) {
      lastTrigger = trigger || null;
      document.querySelectorAll('.modal.show').forEach(function (m) { if (m !== demoModal) m.classList.remove('show'); });
      demoForm.hidden = false; demoDone.hidden = true; demoErr.hidden = true;
      var centre = trigger && trigger.getAttribute('data-centre');
      if (centre) { var r = demoForm.querySelector('input[name="centre"][value="' + centre + '"]'); if (r) r.checked = true; }
      var offer = wonOffer();
      document.getElementById('demo-offer-input').value = offer;
      document.getElementById('demo-page').value = location.pathname.split('/').pop() || 'index.html';
      offerBox.hidden = !offer;
      if (offer) offerBox.querySelector('span').textContent = 'Your reward: ' + offer + ' will be applied.';
      demoModal.classList.add('show');
      document.body.classList.add('modal-open');
      setTimeout(function () { var f = document.getElementById('d-parent'); if (f) f.focus({ preventScroll: true }); }, 350);
    }
    function closeDemo() {
      demoModal.classList.remove('show'); document.body.classList.remove('modal-open');
      if (location.hash === '#book-demo') history.replaceState(null, '', location.pathname + location.search);
      if (lastTrigger) lastTrigger.focus({ preventScroll: true });
    }
    document.addEventListener('click', function (e) {
      var t = e.target.closest('[data-demo]');
      if (!t) return;
      e.preventDefault();
      openDemo(t);
    });
    demoModal.addEventListener('click', function (e) { if (e.target === demoModal || e.target.closest('[data-close]')) closeDemo(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && document.body.classList.contains('modal-open')) closeDemo(); });
    if (location.hash === '#book-demo') openDemo();

    // clear an error highlight as soon as the field is fixed
    demoForm.addEventListener('input', function (e) { var f = e.target.closest('.field'); if (f) f.classList.remove('bad'); demoErr.hidden = true; });
    demoForm.addEventListener('change', function (e) { var f = e.target.closest('.field'); if (f) f.classList.remove('bad'); });

    demoForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = [];
      demoForm.querySelectorAll('[required]').forEach(function (el) {
        var ok = el.type === 'radio' ? !!demoForm.querySelector('input[name="' + el.name + '"]:checked') : el.value.trim() !== '';
        if (el.name === 'phone' && ok) ok = /^\+?[0-9 ]{10,15}$/.test(el.value.trim()) && el.value.replace(/\D/g, '').length >= 10;
        if (!ok) { var f = el.closest('.field'); if (f && bad.indexOf(f) < 0) bad.push(f); }
      });
      demoForm.querySelectorAll('.field.bad').forEach(function (f) { f.classList.remove('bad'); });
      if (bad.length) {
        bad.forEach(function (f) { f.classList.add('bad'); });
        demoErr.textContent = 'Please fill in the highlighted fields (phone needs at least 10 digits).';
        demoErr.hidden = false;
        var first = bad[0].querySelector('input, select'); if (first) first.focus();
        return;
      }
      var btn = demoForm.querySelector('.demo-submit'), lbl = btn.querySelector('.lbl'), old = lbl.textContent;
      btn.disabled = true; btn.classList.add('is-loading'); lbl.textContent = 'Booking…';
      fetch('demo-mail.php', { method: 'POST', body: new FormData(demoForm) })
        .then(function (r) { return r.text(); })
        .then(function (t) {
          if (t.trim() !== 'success') throw new Error('mail');
          document.getElementById('demo-done-name').textContent = document.getElementById('d-parent').value.trim().split(' ')[0];
          demoForm.hidden = true; demoDone.hidden = false;
          demoForm.reset();
          if (typeof confetti === 'function') confetti();
        })
        .catch(function () {
          demoErr.innerHTML = 'Sorry, we couldn\'t send that just now. Please call <a href="tel:+919345895217">+91 93458 95217</a> or <a href="https://wa.me/919345895217" target="_blank" rel="noopener">WhatsApp us</a>.';
          demoErr.hidden = false;
        })
        .finally(function () { btn.disabled = false; btn.classList.remove('is-loading'); lbl.textContent = old; });
    });
  }

  // year
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
