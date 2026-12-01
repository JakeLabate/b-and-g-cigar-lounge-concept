/* B&G's Cigar Lounge concept site */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };

  /* ---------- menu ---------- */
  var menuBtn = $('.menu-btn'), nav = $('.nav');
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      menuBtn.textContent = open ? 'Close' : 'Menu';
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) { menuBtn.click(); menuBtn.focus(); }
    });
  }

  /* ---------- open now (lounge runs on Eastern time, 10 AM to 10 PM daily) ---------- */
  var OPEN = 10, CLOSE = 22;
  function loungeClock() {
    try {
      var parts = new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', hour12: false, weekday: 'long', hour: '2-digit', minute: '2-digit' }).formatToParts(new Date());
      var o = {};
      parts.forEach(function (p) { o[p.type] = p.value; });
      return { day: o.weekday, h: parseInt(o.hour, 10) % 24, m: parseInt(o.minute, 10) };
    } catch (e) { return null; }
  }
  function span(mins) {
    var h = Math.floor(mins / 60), m = mins % 60;
    if (!h) return m + ' min';
    return h + ' hr' + (m ? ' ' + m + ' min' : '');
  }
  function tick() {
    var c = loungeClock();
    if (!c) return;
    var now = c.h * 60 + c.m, isOpen = now >= OPEN * 60 && now < CLOSE * 60, text;
    if (isOpen) {
      var left = CLOSE * 60 - now;
      text = left <= 60 ? 'Open now, closes in ' + span(left) : 'Open now until 10 PM';
    } else if (now < OPEN * 60) {
      var till = OPEN * 60 - now;
      text = till <= 90 ? 'Opens in ' + span(till) : 'Closed now, opens at 10 AM';
    } else {
      text = 'Closed now, opens at 10 AM tomorrow';
    }
    $$('.status').forEach(function (el) {
      el.setAttribute('data-open', isOpen ? 'true' : 'false');
      var t = $('.status__txt', el);
      if (t) t.textContent = text;
    });
    $$('.hours tr[data-day]').forEach(function (tr) {
      tr.classList.toggle('is-today', tr.getAttribute('data-day') === c.day);
    });
  }
  tick();
  setInterval(tick, 30000);

  /* ---------- hero cigar: burns as you scroll, smokes while it sits ---------- */
  var hero = $('.hero'), cigar = $('.cigar');
  if (hero && cigar) {
    var body = $('.cigar__body', cigar), ash = $('.cigar__ash', cigar), ember = $('.cigar__ember', cigar);
    var lastDrop = 0;
    var burn = function () {
      var p = clamp(window.scrollY / (hero.offsetHeight * 0.85), 0, 1);
      var burned = p * 36;                       // percent of the cigar's length gone
      var cycle = 9, drops = Math.floor(burned / cycle);
      body.style.width = (86 - burned) + '%';
      ash.style.width = (3 + (burned % cycle)) + '%';
      if (drops > lastDrop && !calm) dropAsh();
      lastDrop = drops;
    };
    var dropAsh = function () {
      var r = ash.getBoundingClientRect(), c = cigar.getBoundingClientRect();
      var chunk = document.createElement('i');
      chunk.className = 'cigar__chunk';
      chunk.style.left = (r.left - c.left) + 'px';
      chunk.style.width = Math.max(30, c.width * 0.09) + 'px';
      cigar.appendChild(chunk);
      var a = chunk.animate([
        { transform: 'translate(0,0) rotate(0)', opacity: 1 },
        { transform: 'translate(26px,' + (c.height * 3.2) + 'px) rotate(24deg)', opacity: 0 }
      ], { duration: 900, easing: 'cubic-bezier(.4,0,.9,.6)' });
      a.onfinish = function () { chunk.remove(); };
    };
    window.addEventListener('scroll', burn, { passive: true });
    burn();

    var cv = $('.hero__smoke');
    if (cv && !calm && cv.getContext) {
      var ctx = cv.getContext('2d'), W = 0, H = 0, dpr = 1, parts = [], running = false, seen = true, raf = 0, t0 = 0, wind = 0, windTo = 0;
      var sprite = document.createElement('canvas');
      sprite.width = sprite.height = 64;
      var sg = sprite.getContext('2d'), g = sg.createRadialGradient(32, 32, 0, 32, 32, 32);
      g.addColorStop(0, 'rgba(255,252,246,1)');
      g.addColorStop(0.45, 'rgba(255,252,246,.42)');
      g.addColorStop(1, 'rgba(255,252,246,0)');
      sg.fillStyle = g; sg.fillRect(0, 0, 64, 64);
      var size = function () {
        dpr = Math.min(window.devicePixelRatio || 1, 1.5);
        W = hero.clientWidth; H = hero.clientHeight;
        cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      };
      var origin = function () {
        var e = ember.getBoundingClientRect(), h = hero.getBoundingClientRect();
        return { x: e.left - h.left + e.width / 2, y: e.top - h.top + e.height * 0.3, s: e.height };
      };
      var frame = function (now) {
        raf = requestAnimationFrame(frame);
        var dt = Math.min(48, now - (t0 || now)) / 16.67; t0 = now;
        var o = origin(), time = now / 1000;
        wind += (windTo - wind) * 0.02 * dt;
        for (var k = 0; k < 2; k++) {
          parts.push({ x: o.x, y: o.y, age: 0, life: 300 + Math.random() * 160, strand: k, seed: Math.random() * 0.6, r: o.s * 0.1 });
        }
        ctx.clearRect(0, 0, W, H);
        var keep = [];
        for (var i = 0; i < parts.length; i++) {
          var p = parts[i];
          p.age += dt;
          if (p.age > p.life) continue;
          var a = p.age / p.life;
          var rise = p.age * (0.9 + a * 0.9);
          var sway = Math.sin(rise * 0.021 - time * 1.1 + p.strand * 2.4 + p.seed) * (8 + rise * 0.16)
                   + Math.sin(rise * 0.008 + time * 0.5 + p.strand) * rise * 0.12;
          var x = p.x + sway + wind * rise * 0.5;
          var y = p.y - rise;
          if (y < -80) continue;
          var r = p.r + rise * 0.085 + a * a * 46;
          ctx.globalAlpha = 0.2 * Math.min(1, a * 9) * Math.pow(1 - a, 1.5);
          ctx.drawImage(sprite, x - r, y - r, r * 2, r * 2);
          keep.push(p);
        }
        parts = keep;
        ctx.globalAlpha = 1;
      };
      var start = function () { if (!running && seen && !document.hidden) { running = true; t0 = 0; raf = requestAnimationFrame(frame); } };
      var stop = function () { running = false; cancelAnimationFrame(raf); };
      size();
      window.addEventListener('resize', size);
      hero.addEventListener('pointermove', function (e) {
        var o = origin(), h = hero.getBoundingClientRect();
        windTo = clamp((e.clientX - h.left - o.x) / W, -0.6, 0.6) * -0.9;   // smoke leans away from the pointer
      });
      hero.addEventListener('pointerleave', function () { windTo = 0; });
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(function (en) { seen = en[0].isIntersecting; seen ? start() : stop(); }).observe(hero);
      }
      document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });
      setTimeout(start, 900);   // after the ember catches
    }
  }

  /* ---------- panorama: pans with scroll, drag, or arrow keys ---------- */
  $$('.pano').forEach(function (el) {
    var img = $('img', el), off = 0, drag = null;
    var place = function () {
      var range = img.offsetWidth - el.clientWidth;
      if (range <= 0) { img.style.transform = 'translateX(' + (-range / 2) + 'px)'; return; }
      var r = el.getBoundingClientRect(), vh = window.innerHeight;
      var p = calm ? 0.5 : clamp((vh - r.top) / (vh + r.height), 0, 1);
      var x = clamp(p * 0.7 + 0.15 + off, 0, 1);
      img.style.transform = 'translateX(' + (-range * x) + 'px)';
    };
    var nudge = function (d) { off = clamp(off + d, -0.85, 0.85); place(); };
    window.addEventListener('scroll', place, { passive: true });
    window.addEventListener('resize', place);
    if (img.complete) place(); else img.addEventListener('load', place);
    el.addEventListener('pointerdown', function (e) { drag = { x: e.clientX, off: off }; el.setPointerCapture(e.pointerId); });
    el.addEventListener('pointermove', function (e) {
      if (!drag) return;
      var range = Math.max(1, img.offsetWidth - el.clientWidth);
      off = clamp(drag.off - (e.clientX - drag.x) / range, -0.85, 0.85); place();
    });
    ['pointerup', 'pointercancel'].forEach(function (n) { el.addEventListener(n, function () { drag = null; }); });
    el.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { nudge(0.08); e.preventDefault(); }
      if (e.key === 'ArrowLeft') { nudge(-0.08); e.preventDefault(); }
    });
  });

  /* ---------- walk the building ---------- */
  var walk = $('.walk');
  if (walk && 'IntersectionObserver' in window && window.matchMedia('(min-width: 861px)').matches) {
    var stage = $('.walk__stage', walk), steps = $$('.walk__step', walk), shots = $$('img', stage);
    walk.classList.add('walk--live');
    var show = function (i) {
      steps.forEach(function (s, n) { s.classList.toggle('is-on', n === i); });
      shots.forEach(function (s, n) { s.classList.toggle('is-on', n === i); });
      stage.style.setProperty('--mat', steps[i].getAttribute('data-mat'));
    };
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) show(steps.indexOf(en.target)); });
    }, { rootMargin: '-45% 0px -45% 0px' });
    steps.forEach(function (s) { io.observe(s); });
    show(0);
  }

  /* ---------- cigar picker ---------- */
  var pick = $('.pick');
  if (pick) {
    var SIZES = [
      { max: 30, name: 'petit corona', len: 4.5, ring: 42, time: 'about 30 minutes' },
      { max: 45, name: 'corona', len: 5.5, ring: 42, time: 'about 45 minutes' },
      { max: 65, name: 'robusto', len: 5, ring: 50, time: '45 minutes to an hour' },
      { max: 90, name: 'toro', len: 6, ring: 52, time: 'an hour to an hour and a half' },
      { max: 999, name: 'Churchill', len: 7, ring: 48, time: 'an hour and a half to two hours' }
    ];
    var BODY = {
      mild: { adj: 'mild', wrap: 'a Connecticut shade wrapper', color: '#b98a52', band: '#0e47a1',
        note: 'Connecticut shade wrappers are light tan and tend to smoke creamy and easygoing. A common first cigar.' },
      medium: { adj: 'medium-bodied', wrap: 'a Habano or Cameroon wrapper', color: '#7a4a26', band: '#0e47a1',
        note: 'Habano and Cameroon wrappers usually bring more spice and a little sweetness without knocking you back.' },
      full: { adj: 'full-bodied', wrap: 'a dark maduro or oily Habano wrapper', color: '#3d2413', band: '#0e47a1',
        note: 'Full-bodied blends hit harder, so smoke slowly and eat first. A dark wrapper adds sweetness, but the strength comes from the filler, so let the counter steer you.' }
    };
    var DRINK = {
      coffee: { fit: 'mild medium', ok: 'Coffee with a mild or medium cigar is the classic morning pairing, and the coffee at B&G’s is free.',
        clash: 'A full-bodied cigar can flatten a regular cup of coffee. Ask for the darkest roast, or step down to medium.' },
      bourbon: { fit: 'medium full', ok: 'Bourbon’s caramel and oak stand up well to medium and full-bodied cigars.',
        clash: 'Bourbon can run right over a mild cigar. Pour light, or step up to medium.' },
      rum: { fit: 'medium full', ok: 'Aged rum’s sweetness sits well next to a medium cigar or a maduro.',
        clash: 'Rum’s sweetness can drown out a mild cigar. Step up to medium if you want to taste both.' },
      beer: { fit: 'mild medium full', ok: 'Match weight to weight: a lager with something mild, a stout or porter with a maduro.', clash: '' },
      wine: { fit: 'mild medium', ok: 'Whites and sparkling wines suit a mild cigar. A red can carry a medium one.',
        clash: 'A full-bodied cigar will bury most wines. A big red is your best shot.' },
      water: { fit: 'mild medium full', ok: 'Nothing wrong with keeping your palate clear. Sparkling water resets it between draws.', clash: '' }
    };
    var range = $('#pick-time', pick), outMin = $('#pick-min', pick), ask = $('#pick-ask', pick), spec = $('#pick-spec', pick),
        n1 = $('#pick-n1', pick), n2 = $('#pick-n2', pick), viz = $('#pick-viz', pick);
    var draw = function (s, b) {
      var px = 100, L = s.len * px, D = s.ring / 64 * px, y = 46 - D / 2, x0 = 12, cap = D * 0.62;
      var ticks = '';
      for (var i = 0; i <= 7; i++) {
        var tx = x0 + i * px;
        ticks += '<line x1="' + tx + '" y1="92" x2="' + tx + '" y2="104" stroke="#121b33" stroke-width="2"/>' +
                 '<text x="' + tx + '" y="122" text-anchor="middle" font-size="15" font-weight="600" fill="#121b33">' + i + (i === 7 ? ' in' : '') + '</text>';
        if (i < 7) ticks += '<line x1="' + (tx + px / 2) + '" y1="92" x2="' + (tx + px / 2) + '" y2="99" stroke="#121b33" stroke-width="1.5"/>';
      }
      var path = 'M' + (x0 + cap) + ' ' + y + ' H' + (x0 + L) + ' V' + (y + D) + ' H' + (x0 + cap) +
                 ' C' + (x0 + cap * 0.3) + ' ' + (y + D) + ' ' + x0 + ' ' + (y + D * 0.78) + ' ' + x0 + ' ' + (y + D / 2) +
                 ' C' + x0 + ' ' + (y + D * 0.22) + ' ' + (x0 + cap * 0.3) + ' ' + y + ' ' + (x0 + cap) + ' ' + y + ' Z';
      viz.innerHTML =
        '<svg viewBox="0 0 740 128" role="img" aria-label="A ' + s.name + ' drawn to scale: ' + s.len + ' inches long, ring gauge ' + s.ring + '">' +
        '<defs><linearGradient id="pk-sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffdeb0" stop-opacity=".38"/><stop offset=".4" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#140800" stop-opacity=".45"/></linearGradient></defs>' +
        '<path d="' + path + '" fill="' + b.color + '"/><path d="' + path + '" fill="url(#pk-sh)"/>' +
        '<rect x="' + (x0 + cap + 34) + '" y="' + (y - 0.5) + '" width="54" height="' + (D + 1) + '" fill="' + b.band + '"/>' +
        '<rect x="' + (x0 + cap + 38) + '" y="' + (y - 0.5) + '" width="2.5" height="' + (D + 1) + '" fill="#e8cf9a"/>' +
        '<rect x="' + (x0 + cap + 81.5) + '" y="' + (y - 0.5) + '" width="2.5" height="' + (D + 1) + '" fill="#e8cf9a"/>' +
        '<line x1="' + x0 + '" y1="92" x2="' + (x0 + 700) + '" y2="92" stroke="#121b33" stroke-width="2"/>' + ticks + '</svg>';
    };
    var update = function () {
      var mins = parseInt(range.value, 10);
      var str = ($('input[name=body]:checked', pick) || {}).value || 'medium';
      var drk = ($('input[name=drink]:checked', pick) || {}).value || 'coffee';
      var s = SIZES.filter(function (z) { return mins <= z.max; })[0], b = BODY[str], d = DRINK[drk];
      var pct = (mins - range.min) / (range.max - range.min) * 100;
      range.style.setProperty('--fill', pct + '%');
      outMin.textContent = mins >= 120 ? '2 hours' : mins >= 60 ? '1 hr' + (mins % 60 ? ' ' + (mins % 60) + ' min' : '') : mins + ' min';
      ask.textContent = '“A ' + b.adj + ' ' + s.name + ' in ' + b.wrap + ', please.”';
      spec.textContent = 'A ' + s.name + ' is typically ' + String(s.len).replace('.5', '½') + ' inches long with a ' + s.ring + ' ring gauge, good for ' + s.time + '.';
      n1.textContent = b.note;
      n2.textContent = d.fit.indexOf(str) > -1 ? d.ok : d.clash;
      draw(s, b);
    };
    pick.addEventListener('input', update);
    update();
  }

  /* ---------- makers filter ---------- */
  var fin = $('#maker-q');
  if (fin) {
    var items = $$('.shelf li'), none = $('#maker-none'), count = $('#maker-n');
    fin.addEventListener('input', function () {
      var q = fin.value.trim().toLowerCase(), n = 0;
      items.forEach(function (li) {
        var hit = !q || li.textContent.toLowerCase().indexOf(q) > -1;
        li.hidden = !hit; if (hit) n++;
      });
      none.hidden = n > 0;
      count.textContent = q ? n + ' of ' + items.length + ' makers' : items.length + ' makers';
    });
  }

  /* ---------- humidor count bars ---------- */
  var cnt = $('.count');
  if (cnt && 'IntersectionObserver' in window && !calm) {
    cnt.classList.add('count--wait');
    new IntersectionObserver(function (en, o) {
      if (en[0].isIntersecting) { cnt.classList.remove('count--wait'); o.disconnect(); }
    }, { threshold: 0.4 }).observe(cnt);
  }

  /* ---------- gallery ---------- */
  var box = $('.box');
  if (box && box.showModal) {
    var thumbs = $$('.gal button'), big = $('.box__img img', box), cap = $('.box__cap', box), at = 0;
    var open = function (i) {
      at = (i + thumbs.length) % thumbs.length;
      var im = $('img', thumbs[at]);
      big.src = thumbs[at].getAttribute('data-full');
      big.alt = im.alt;
      cap.textContent = $('span', thumbs[at]).textContent + ' (' + (at + 1) + ' of ' + thumbs.length + ')';
      if (!box.open) box.showModal();
    };
    thumbs.forEach(function (b, i) { b.addEventListener('click', function () { open(i); }); });
    $('[data-prev]', box).addEventListener('click', function () { open(at - 1); });
    $('[data-next]', box).addEventListener('click', function () { open(at + 1); });
    $('[data-close]', box).addEventListener('click', function () { box.close(); });
    box.addEventListener('close', function () { thumbs[at].focus(); });
    box.addEventListener('click', function (e) { if (e.target === box) box.close(); });
    box.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') open(at + 1);
      if (e.key === 'ArrowLeft') open(at - 1);
    });
  }

  /* ---------- video ---------- */
  /* A poster with a play button until asked; then the real player takes its place. */
  function embedOf(el) {
    return el.getAttribute('data-src') ||
      'https://www.youtube-nocookie.com/embed/' + el.getAttribute('data-id') + '?autoplay=1&rel=0';
  }
  function play(box, src, title) {
    var old = box.querySelector('iframe'), btn = box.querySelector('button');
    if (old) old.remove();
    if (btn) btn.remove();
    var f = document.createElement('iframe');
    f.src = src;
    f.title = title;
    f.allow = 'accelerometer; autoplay; encrypted-media; fullscreen; picture-in-picture';
    f.allowFullscreen = true;
    f.referrerPolicy = 'strict-origin-when-cross-origin';
    box.appendChild(f);
    f.focus();
  }
  $$('.video button').forEach(function (b) {
    b.addEventListener('click', function () { play(b.parentNode, embedOf(b), b.getAttribute('data-title')); });
  });
  $$('.reel').forEach(function (reel) {
    var box = document.getElementById(reel.getAttribute('data-for')), picks = $$('button', reel);
    picks.forEach(function (b) {
      b.addEventListener('click', function () {
        picks.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        play(box, embedOf(b), b.getAttribute('data-title'));
        box.scrollIntoView({ block: 'nearest', behavior: calm ? 'auto' : 'smooth' });
      });
    });
  });
})();
