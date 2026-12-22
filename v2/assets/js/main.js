/* Tekzow STEMHub v2 */
(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var body = document.body;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* nav: hide on scroll down, show on scroll up */
  var navWrap = $('.nav-wrap'), lastY = 0;
  window.addEventListener('scroll', function () {
    var y = window.scrollY;
    if (navWrap && !body.classList.contains('menu-open')) navWrap.classList.toggle('hide', y > 300 && y > lastY);
    lastY = y;
  }, { passive: true });

  var burger = $('.burger');
  if (burger) burger.addEventListener('click', function () {
    var open = body.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open);
  });
  $$('.menu a').forEach(function (a) { a.addEventListener('click', function () { body.classList.remove('menu-open'); }); });
  $$('.has-dd > button').forEach(function (b) {
    b.addEventListener('click', function () {
      var li = b.parentNode, open = li.classList.toggle('open');
      b.setAttribute('aria-expanded', open);
    });
  });
  document.addEventListener('click', function (e) {
    $$('.has-dd.open').forEach(function (li) { if (!li.contains(e.target) && window.innerWidth > 980) li.classList.remove('open'); });
  });

  /* hero word rotator */
  var rot = $$('.rotator span');
  if (rot.length > 1) {
    var ri = 0;
    setInterval(function () {
      var cur = rot[ri]; ri = (ri + 1) % rot.length; var nxt = rot[ri];
      cur.classList.remove('on'); cur.classList.add('out');
      nxt.classList.remove('out'); nxt.classList.add('on');
      setTimeout(function () { cur.classList.remove('out'); }, 650);
    }, 2400);
  }

  /* reveal + count-up */
  function countUp(el) {
    var end = parseInt(el.getAttribute('data-count'), 10), t0 = null;
    if (reduce) { el.textContent = end; return; }
    function step(t) { if (!t0) t0 = t; var p = Math.min((t - t0) / 1400, 1); el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(step); }
    el.textContent = '0'; requestAnimationFrame(step);
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add('in');
        $$('[data-count]', en.target).forEach(countUp);
        io.unobserve(en.target);
      });
    }, { threshold: .12, rootMargin: '0px 0px -40px 0px' });
    $$('.rv').forEach(function (el) { io.observe(el); });
  } else { $$('.rv').forEach(function (el) { el.classList.add('in'); }); }

  /* level finder */
  var finder = $('[data-finder]');
  if (finder) {
    var levels = JSON.parse(finder.getAttribute('data-finder'));
    var range = $('#age-range', finder), card = $('#level-card', finder), dots = $$('.level-dots button', finder);
    var shown = 1;
    function show(n) {
      var L = levels[n - 1];
      if (n !== shown) { card.classList.remove('swap'); void card.offsetWidth; card.classList.add('swap'); }
      shown = n;
      $('#lv-tag', card).textContent = 'Level ' + L.n + ' · ' + L.ages;
      $('#lv-name', card).textContent = L.name;
      $('#lv-desc', card).textContent = L.desc;
      $('#lv-chips', card).innerHTML = L.chips.map(function (c) { return '<span>' + c + '</span>'; }).join('');
      dots.forEach(function (d) { d.classList.toggle('on', +d.getAttribute('data-level') === n); });
    }
    function fromAge() {
      var a = +range.value;
      $('#age-val', finder).textContent = a >= 14 ? '14+' : a;
      range.style.setProperty('--p', ((a - range.min) / (range.max - range.min) * 100) + '%');
      for (var i = 0; i < levels.length; i++) if (a >= levels[i].min && a <= levels[i].max) { show(levels[i].n); break; }
    }
    range.addEventListener('input', fromAge);
    dots.forEach(function (d) {
      d.addEventListener('click', function () { var L = levels[+d.getAttribute('data-level') - 1]; range.value = L.min; fromAge(); });
    });
    fromAge();
  }

  /* modals */
  var lastFocus = null;
  function openModal(m) {
    lastFocus = document.activeElement;
    $$('.modal.show').forEach(function (o) { o.classList.remove('show'); });
    m.classList.add('show'); body.style.overflow = 'hidden'; body.classList.add('modal-open');
    var f = $('input:not([type=hidden]):not([tabindex="-1"]), button', m); if (f) setTimeout(function () { f.focus({ preventScroll: true }); }, 60);
  }
  function closeModal(m) {
    m.classList.remove('show');
    if (!$('.modal.show')) { body.style.overflow = ''; body.classList.remove('modal-open'); }
    if (location.hash === '#book-demo') history.replaceState(null, '', location.pathname + location.search);
    if (lastFocus) lastFocus.focus({ preventScroll: true });
  }
  $$('.modal').forEach(function (m) {
    m.addEventListener('click', function (e) { if (e.target === m || e.target.closest('[data-close]')) closeModal(m); });
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { var m = $('.modal.show'); if (m) closeModal(m); } });

  /* confetti */
  function confetti() {
    if (reduce) return;
    var cols = ['#1d75f3', '#1ba4f7', '#fec624', '#001b48', '#7b61ff', '#22c3a6'];
    for (var i = 0; i < 70; i++) {
      var c = document.createElement('i'); c.className = 'confetti';
      c.style.left = Math.random() * 100 + 'vw'; c.style.background = cols[i % cols.length];
      c.style.setProperty('--dx', (Math.random() * 200 - 100) + 'px'); c.style.setProperty('--rot', (Math.random() * 900) + 'deg');
      c.style.animationDuration = (1.8 + Math.random() * 1.6) + 's'; c.style.animationDelay = Math.random() * .3 + 's';
      body.appendChild(c); setTimeout(function (el) { el.remove(); }.bind(null, c), 3800);
    }
  }

  /* gift + scratch card */
  var PRIZES = [
    { title: '5% OFF', sub: 'on our 6-month certified Robotics course', msg: '5% OFF on the 6-month certified Robotics course' },
    { title: '3 FREE', sub: 'Robotics classes for your child', msg: '3 FREE Robotics classes' }
  ];
  var GKEY = 'stemhub_gift_v1';
  function getGift() { try { return JSON.parse(localStorage.getItem(GKEY) || 'null'); } catch (e) { return null; } }
  function setGift(g) { try { localStorage.setItem(GKEY, JSON.stringify(g)); } catch (e) {} }
  var giftBtn = $('#gift-btn'), giftModal = $('#gift-modal');
  if (giftBtn && giftModal) {
    var saved = getGift();
    var pi = saved && PRIZES[saved.i] ? saved.i : Math.floor(Math.random() * PRIZES.length);
    var prize = PRIZES[pi], revealed = !!(saved && saved.r);
    if (!saved) setGift({ i: pi, r: false });
    $('#prize-title').textContent = prize.title; $('#prize-sub').textContent = prize.sub;
    var claim = $('#gift-claim');
    claim.href = 'https://wa.me/919345895217?text=' + encodeURIComponent("Hi Tekzow STEMHub! I won \"" + prize.msg + "\" on your website scratch card. I'd like to book a class.");
    var sc = $('#scratch'), cv = $('#scratch-canvas'), ctx = cv.getContext('2d'), drawn = false;
    if (revealed) giftBtn.classList.add('claimed');

    function paint() {
      var r = sc.getBoundingClientRect(), dpr = window.devicePixelRatio || 1;
      cv.width = r.width * dpr; cv.height = r.height * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var g = ctx.createLinearGradient(0, 0, r.width, r.height);
      g.addColorStop(0, '#1d75f3'); g.addColorStop(1, '#1ba4f7');
      ctx.fillStyle = g; ctx.fillRect(0, 0, r.width, r.height);
      ctx.fillStyle = 'rgba(255,255,255,.12)';
      for (var y = 0; y < r.height; y += 18) for (var x = (y / 18 % 2) * 9; x < r.width; x += 18) { ctx.beginPath(); ctx.arc(x, y, 2, 0, 7); ctx.fill(); }
      ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.font = '600 24px Fredoka, sans-serif'; ctx.fillText('Scratch here', r.width / 2, r.height / 2 - 12);
      ctx.font = '400 15px Jost, sans-serif'; ctx.fillStyle = 'rgba(255,255,255,.85)'; ctx.fillText('Rub with your finger or mouse', r.width / 2, r.height / 2 + 18);
      drawn = true;
    }
    function reveal() {
      if (sc.classList.contains('revealed')) return;
      sc.classList.add('revealed'); revealed = true; setGift({ i: pi, r: true });
      $('#gift-acts').hidden = false; $('#gift-reveal').hidden = true;
      $('#gift-hint').textContent = 'Congratulations! Here is your reward.';
      giftBtn.classList.add('claimed'); confetti();
    }
    var down = false, last = null;
    function pt(e) { var r = cv.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; }
    function scratch(p) {
      ctx.globalCompositeOperation = 'destination-out'; ctx.lineWidth = 46; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      ctx.beginPath(); ctx.moveTo((last || p).x, (last || p).y); ctx.lineTo(p.x, p.y); ctx.stroke(); last = p;
    }
    function cleared() {
      var d = ctx.getImageData(0, 0, cv.width, cv.height).data, n = 0, t = 0;
      for (var i = 3; i < d.length; i += 64) { t++; if (d[i] === 0) n++; }
      return n / t;
    }
    cv.addEventListener('pointerdown', function (e) { down = true; last = null; cv.setPointerCapture(e.pointerId); scratch(pt(e)); });
    cv.addEventListener('pointermove', function (e) { if (down) scratch(pt(e)); });
    function up() { if (!down) return; down = false; last = null; if (cleared() > .45) reveal(); }
    cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
    $('#gift-reveal').addEventListener('click', reveal);

    giftBtn.addEventListener('click', function () {
      openModal(giftModal);
      if (revealed) { sc.classList.add('revealed'); $('#gift-acts').hidden = false; $('#gift-reveal').hidden = true; $('#gift-hint').textContent = 'Your reward is saved. Claim it when you book.'; }
      else if (!drawn) requestAnimationFrame(paint);
    });
  }
  function currentOffer() { var g = getGift(); return g && g.r && PRIZES[g.i] ? PRIZES[g.i].msg : ''; }

  /* demo pop-up */
  var demoModal = $('#demo-modal'), demoForm = $('#demo-form');
  function openDemo(centre) {
    if (!demoModal) return;
    $('#demo-form').hidden = false; $('#demo-done').hidden = true; $('#demo-err').hidden = true;
    var offer = currentOffer(), bar = $('#offer-bar');
    $('#offer-input').value = offer; $('#page-input').value = document.title;
    bar.hidden = !offer; if (offer) $('span', bar).textContent = 'Your reward: ' + offer;
    if (centre) $$('input[name=centre]', demoForm).forEach(function (r) { r.checked = r.value === centre; });
    openModal(demoModal);
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('[data-demo]'); if (!a) return;
    e.preventDefault(); body.classList.remove('menu-open'); openDemo(a.getAttribute('data-centre'));
  });
  if (location.hash === '#book-demo') openDemo();

  if (demoForm) {
    demoForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true;
      $$('.field', demoForm).forEach(function (f) { f.classList.remove('bad'); });
      $$('[required]', demoForm).forEach(function (inp) {
        var f = inp.closest('.field'), bad;
        if (inp.type === 'radio') bad = !$('input[name="' + inp.name + '"]:checked', demoForm);
        else if (inp.type === 'tel') bad = inp.value.replace(/\D/g, '').length < 10;
        else bad = !inp.value.trim();
        if (bad) { ok = false; f.classList.add('bad'); }
      });
      if (!ok) { var b = $('.field.bad', demoForm); if (b) b.scrollIntoView({ block: 'center', behavior: 'smooth' }); return; }
      var btn = $('button[type=submit]', demoForm), lbl = $('.lbl', btn), err = $('#demo-err');
      btn.classList.add('loading'); lbl.textContent = 'Booking...'; err.hidden = true;
      fetch('demo-mail.php', { method: 'POST', body: new FormData(demoForm) })
        .then(function (r) { return r.text(); })
        .then(function (t) {
          if (t.trim() !== 'success') throw new Error(t);
          $('#done-name').textContent = $('#d-parent').value.trim().split(' ')[0];
          demoForm.hidden = true; $('#demo-done').hidden = false; demoForm.reset(); confetti();
        })
        .catch(function () {
          err.innerHTML = 'Sorry, we couldn\'t send that. Please call <a href="tel:+919345895217">+91 93458 95217</a> or <a href="https://wa.me/919345895217" target="_blank" rel="noopener">WhatsApp us</a>.';
          err.hidden = false;
        })
        .then(function () { btn.classList.remove('loading'); lbl.textContent = 'Book my free demo'; });
    });
    $$('input, select', demoForm).forEach(function (i) { i.addEventListener('input', function () { var f = i.closest('.field'); if (f) f.classList.remove('bad'); }); });
  }

  /* page forms (school + student) */
  $$('form[data-endpoint]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = $('button[type=submit]', form), lbl = $('.lbl', btn), txt = lbl.textContent;
      btn.classList.add('loading'); lbl.textContent = 'Sending...';
      fetch(form.getAttribute('data-endpoint'), { method: 'POST', body: new FormData(form) })
        .then(function (r) { return r.text(); })
        .then(function (t) { if (t.trim() !== 'success') throw 0; form.reset(); openModal($('#modal-ok')); })
        .catch(function () { openModal($('#modal-err')); })
        .then(function () { btn.classList.remove('loading'); lbl.textContent = txt; });
    });
  });
})();
