/* Tekzow STEMHub v2 */
(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var body = document.body;
  if (/[?&]motion=on/.test(location.search)) { try { sessionStorage.setItem('motion', 'on'); } catch (e) {} }
  var forceMotion = false; try { forceMotion = sessionStorage.getItem('motion') === 'on'; } catch (e) {}
  if (forceMotion) document.documentElement.classList.add('motion-on');
  var reduce = !forceMotion && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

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
    function step(t) { if (!t0) t0 = t; var p = Math.min((t - t0) / 1400, 1); el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(step); else { var b = el.closest('b'); if (b) b.classList.add('done'); } }
    el.textContent = '0'; requestAnimationFrame(step);
  }

  /* ---- motion setup (before observing) ---- */
  if (!reduce) {
    // word-by-word section headings
    $$('.sec h2, .sec-sm h2, .page-top h1').forEach(function (h) {
      if (h.closest('.finder')) return;
      var i = 0;
      (function walk(node) {
        Array.prototype.slice.call(node.childNodes).forEach(function (n) {
          if (n.nodeType === 3) {
            var frag = document.createDocumentFragment();
            n.textContent.split(/(\s+)/).forEach(function (part) {
              if (!part) return;
              if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
              var w = document.createElement('span'); w.className = 'w';
              var s = document.createElement('span'); s.textContent = part; s.style.setProperty('--i', i++);
              w.appendChild(s); frag.appendChild(w);
            });
            n.parentNode.replaceChild(frag, n);
          } else if (n.nodeType === 1 && n.tagName !== 'BR') {
            if (n.classList.contains('grad-text') || n.classList.contains('squiggle')) {
              var w = document.createElement('span'); w.className = 'w'; n.parentNode.insertBefore(w, n);
              var s = document.createElement('span'); s.style.setProperty('--i', i++); w.appendChild(s); s.appendChild(n);
            } else walk(n);
          }
        });
      })(h);
      h.classList.add('words');
    });
    // staggered grids
    $$('.cards, .centres, .glass-grid, .stats, .faq').forEach(function (g) {
      g.classList.add('stagger');
      Array.prototype.slice.call(g.children).forEach(function (c, k) { c.style.setProperty('--i', k); c.classList.remove('rv', 'rv-d0', 'rv-d1', 'rv-d2'); c.classList.add('in'); });
    });
    $$('.journey .step').forEach(function (s, k) { s.style.setProperty('--i', k); });
    $$('.centre').forEach(function (s, k) { s.style.setProperty('--i', k); });
    $$('.art-card .media, .page-top .media').forEach(function (m) { m.classList.add('reveal-img'); });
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
    $$('.rv, .words, .stagger, .journey, .reveal-img').forEach(function (el) { io.observe(el); });
  } else { $$('.rv, .words, .stagger, .journey, .reveal-img').forEach(function (el) { el.classList.add('in'); }); }

  /* level finder */
  var finder = $('[data-finder]');
  if (finder) {
    var levels = JSON.parse(finder.getAttribute('data-finder'));
    var range = $('#age-range', finder), card = $('#level-card', finder), dots = $$('.level-dots button', finder);
    var shown = 1;
    function show(n) {
      var L = levels[n - 1];
      if (n !== shown) { card.classList.remove('swap'); void card.offsetWidth; card.classList.add('swap'); burst(card); }
      shown = n;
      $('#lv-tag', card).textContent = 'Level ' + L.n + ' · ' + L.ages;
      $('#lv-name', card).textContent = L.name;
      $('#lv-desc', card).textContent = L.desc;
      $('#lv-chips', card).innerHTML = L.chips.map(function (c) { return '<span>' + c + '</span>'; }).join('');
      dots.forEach(function (d) { d.classList.toggle('on', +d.getAttribute('data-level') === n); });
    }
    function fromAge() {
      var a = +range.value, av = $('#age-val', finder), txt = a >= 14 ? '14+' : String(a);
      if (av.textContent !== txt && !reduce) { av.classList.remove('pop'); void av.offsetWidth; av.classList.add('pop'); }
      av.textContent = txt;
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
  /* ---------- motion pack ---------- */
  function burst(host) {
    if (reduce) return;
    var cols = ['#fec624', '#ffffff', '#1ba4f7', '#ffd85a'];
    for (var i = 0; i < 16; i++) {
      var b = document.createElement('i'); b.className = 'burst';
      var a = Math.PI * 2 * i / 16, d = 70 + Math.random() * 60;
      b.style.left = '50%'; b.style.top = '40%'; b.style.background = cols[i % cols.length];
      b.style.setProperty('--bx', Math.cos(a) * d + 'px'); b.style.setProperty('--by', Math.sin(a) * d + 'px');
      host.appendChild(b); setTimeout(function (el) { el.remove(); }.bind(null, b), 900);
    }
  }
  if (!reduce) {
    // scroll progress bar
    var bar = document.createElement('div'); bar.className = 'progress'; body.appendChild(bar);
    var ticking = false;
    window.addEventListener('scroll', function () {
      if (ticking) return; ticking = true;
      requestAnimationFrame(function () {
        var h = document.documentElement.scrollHeight - innerHeight;
        bar.style.transform = 'scaleX(' + (h > 0 ? scrollY / h : 0) + ')'; ticking = false;
      });
    }, { passive: true });

    var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

    // 3D tilt + shine on tiles and cards
    if (fine) $$('.tile, .gcard, .centre, .card, .lab').forEach(function (el) {
      el.classList.add('tilt');
      var sh = document.createElement('span'); sh.className = 'shine'; el.appendChild(sh);
      var max = el.classList.contains('tile') ? 7 : 5;
      el.addEventListener('pointermove', function (e) {
        var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        el.style.transition = 'transform .1s';
        el.style.transform = 'perspective(900px) rotateX(' + ((.5 - y) * max) + 'deg) rotateY(' + ((x - .5) * max) + 'deg) translateY(-6px)';
        el.style.setProperty('--mx', x * 100 + '%'); el.style.setProperty('--my', y * 100 + '%');
      });
      el.addEventListener('pointerleave', function () { el.style.transition = 'transform .6s cubic-bezier(.2,.8,.2,1)'; el.style.transform = ''; });
    });

    // magnetic + ripple buttons
    $$('.btn').forEach(function (b) {
      if (fine) {
        b.addEventListener('pointermove', function (e) {
          var r = b.getBoundingClientRect();
          b.style.transform = 'translate(' + (e.clientX - r.left - r.width / 2) * .15 + 'px,' + ((e.clientY - r.top - r.height / 2) * .25 - 3) + 'px)';
        });
        b.addEventListener('pointerleave', function () { b.style.transform = ''; });
      }
      b.addEventListener('pointerdown', function (e) {
        var r = b.getBoundingClientRect(), s = Math.max(r.width, r.height), rp = document.createElement('span');
        rp.className = 'ripple'; rp.style.width = rp.style.height = s + 'px';
        rp.style.left = (e.clientX - r.left - s / 2) + 'px'; rp.style.top = (e.clientY - r.top - s / 2) + 'px';
        b.appendChild(rp); setTimeout(function () { rp.remove(); }, 650);
      });
    });

    // hero: mouse parallax + sparkles
    var art = $('.hero-art');
    if (art) {
      var STAR4 = '<svg viewBox="0 0 24 24"><path d="M12 0l2.6 9.4L24 12l-9.4 2.6L12 24l-2.6-9.4L0 12l9.4-2.6z"/></svg>';
      [[8, 30, 0], [88, 18, .8], [80, 82, 1.6], [16, 74, 2.2], [52, 4, 1.2]].forEach(function (p) {
        var s = document.createElement('span'); s.className = 'sparkle'; s.innerHTML = STAR4;
        s.style.left = p[0] + '%'; s.style.top = p[1] + '%'; s.style.animationDelay = p[2] + 's'; art.appendChild(s);
      });
      if (fine) {
        var hero = $('.hero'), chips = $$('.chip', art), media = $('.media', art), disc = $('.disc', art);
        hero.addEventListener('pointermove', function (e) {
          var x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5;
          if (media) media.style.transform = 'translate(' + x * -14 + 'px,' + y * -14 + 'px)';
          if (disc) disc.style.transform = 'translate(' + x * 10 + 'px,' + y * 10 + 'px)';
          chips.forEach(function (c, k) { c.style.translate = (x * (24 + k * 10)) + 'px ' + (y * (24 + k * 10)) + 'px'; });
        });
      }
    }

    // gift box says hello once
    var gb = $('#gift-btn');
    if (gb && !gb.classList.contains('claimed')) {
      var pk = document.createElement('span'); pk.className = 'peek'; pk.textContent = 'A surprise is waiting for you!'; gb.appendChild(pk);
      setTimeout(function () { gb.classList.add('peeking'); }, 4000);
      setTimeout(function () { gb.classList.remove('peeking'); }, 9000);
    }
  }
})();
