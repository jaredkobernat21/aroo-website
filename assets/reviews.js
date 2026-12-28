// Google review carousel for aroodog.com.
// Fills every [data-reviews] block with live 5-star reviews from the
// aroo-google-reviews Supabase function.
(function () {
  var ENDPOINT = 'https://pgcospvlhorcvssafjoo.supabase.co/functions/v1/aroo-google-reviews';
  var WRITE_URL = 'https://g.page/r/CSEv50ucIH2yEBM/review';
  var blocks = document.querySelectorAll('[data-reviews]');
  if (!blocks.length) return;

  var STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z"/></svg>';
  var G = '<svg class="rv-g" viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>';
  function stars(n) { var s = ''; for (var i = 0; i < n; i++) s += STAR; return '<span class="rv-stars" role="img" aria-label="' + n + ' out of 5 stars">' + s + '</span>'; }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  // Letter-avatar colors for reviewers without a photo, like Google's.
  // Known colors are copied from the Business Profile; anyone else gets a
  // steady color from Google's avatar palette, picked from their name.
  var AVATAR_COLORS = {
    'Jessica Anderson': '#853EAC',
    'Keri Ahlf': '#4E9A52',
    'Tucker Pruett': '#4A5154',
    'Jessica W.': '#2B3F96',
    'Seth P.': '#512DA8',
    'Heather R.': '#5D4037'
  };
  var AVATAR_PALETTE = ['#1A73E8', '#E8710A', '#188038', '#C5221F', '#7B1FA2', '#00796B', '#3949AB', '#C2185B', '#5D4037', '#0277BD'];
  function avatarColor(name) {
    name = String(name || '');
    if (AVATAR_COLORS[name]) return AVATAR_COLORS[name];
    var h = 0;
    for (var i = 0; i < name.length; i++) h = (h * 31 + name.charCodeAt(i)) >>> 0;
    return AVATAR_PALETTE[h % AVATAR_PALETTE.length];
  }
  // Reviewer photos we host ourselves, used when Google doesn't send one.
  var PHOTOS = {
    'Jeanette Wood': '/assets/reviews/jeanette.jpg',
    'Chris Hancock': '/assets/reviews/chris.jpg?v=3'
  };
  function safeUrl(u) { return /^(https:\/\/|\/(?!\/))/.test(u || '') ? u : null; }

  function card(r) {
    // "Chris Hancock" -> "Chris H."
    var parts = String(r.author || '').trim().split(/\s+/);
    var author = esc(parts.length > 1 ? parts[0] + ' ' + parts[parts.length - 1].charAt(0).toUpperCase() + '.' : parts[0]);
    var authorUrl = safeUrl(r.authorUrl);
    var photo = safeUrl(r.photo || PHOTOS[r.author]);
    var url = safeUrl(r.url);
    var avatar = photo
      ? '<span class="rv-avatar"><img src="' + esc(photo) + '" alt="" referrerpolicy="no-referrer" loading="lazy" width="44" height="44"></span>'
      : '<span class="rv-avatar" aria-hidden="true" style="background:' + avatarColor(r.author) + '">' + esc(r.author.charAt(0).toUpperCase()) + '</span>';
    var name = authorUrl
      ? '<a class="rv-name" href="' + esc(authorUrl) + '" target="_blank" rel="noopener">' + author + '</a>'
      : '<span class="rv-name">' + author + '</span>';
    var long = r.text.length > 240;
    return '<figure class="rv-card">' + stars(5) +
      '<blockquote>&ldquo;' + esc(r.text) + '&rdquo;</blockquote>' +
      (long ? '<button type="button" class="rv-more" aria-expanded="false">Read more</button>' : '') +
      '<figcaption class="rv-author">' + avatar + '<span>' + name +
      (r.when ? '<span class="rv-when">' + esc(r.when) + '</span>' : '') + '</span>' + G + '</figcaption></figure>';
  }

  // Grid card (home page): avatar on top, name, source, stars, centered quote.
  function gridCard(r) {
    var parts = String(r.author || '').trim().split(/\s+/);
    var author = esc(parts.length > 1 ? parts[0] + ' ' + parts[parts.length - 1].charAt(0).toUpperCase() + '.' : parts[0]);
    var photo = safeUrl(r.photo || PHOTOS[r.author]);
    var avatar = photo
      ? '<span class="rv-avatar"><img src="' + esc(photo) + '" alt="" referrerpolicy="no-referrer" loading="lazy" width="64" height="64"></span>'
      : '<span class="rv-avatar" aria-hidden="true" style="background:' + avatarColor(r.author) + '">' + esc(String(r.author || '?').charAt(0).toUpperCase()) + '</span>';
    // "Read more" shows only when the quote is actually cut off (see fitMore).
    return '<figure class="rv-gcard">' + avatar +
      '<figcaption><span class="rv-name">' + author + '</span><span class="rv-src">Google review</span></figcaption>' +
      stars(5) + '<blockquote>&ldquo;' + esc(r.text) + '&rdquo;</blockquote>' +
      '<button type="button" class="rv-more" aria-expanded="false" hidden>Read more</button></figure>';
  }

  // Card row (home page): Google logo in the corner, stars leading into the
  // quote, reviewer at the bottom.
  function rowCard(r) {
    var parts = String(r.author || '').trim().split(/\s+/);
    var author = esc(parts.length > 1 ? parts[0] + ' ' + parts[parts.length - 1].charAt(0).toUpperCase() + '.' : parts[0]);
    var photo = safeUrl(r.photo || PHOTOS[r.author]);
    var avatar = photo
      ? '<span class="rv-avatar"><img src="' + esc(photo) + '" alt="" referrerpolicy="no-referrer" loading="lazy" width="44" height="44"></span>'
      : '<span class="rv-avatar" aria-hidden="true" style="background:#15B5B0">' + esc(String(r.author || '?').charAt(0).toUpperCase()) + '</span>';
    return '<figure class="rv-gcard rv-rcard">' + G +
      '<blockquote>' + stars(5) + ' ' + esc(r.text) + '</blockquote>' +
      '<button type="button" class="rv-more" aria-expanded="false" hidden>Read more</button>' +
      '<figcaption>' + avatar + '<span><span class="rv-name">' + author + '</span><span class="rv-src">Google review</span></span></figcaption></figure>';
  }

  // Grid mode: a row of cards that scrolls sideways when there are more than fit.
  function wireGrid(root) {
    var track = root.querySelector('.rv-track');
    var controls = root.querySelector('.rv-controls');
    var prev = root.querySelector('.rv-prev');
    var next = root.querySelector('.rv-next');
    var dots = root.querySelector('.rv-dots');
    if (dots) dots.remove();
    function step() { var c = track.firstElementChild; return c ? c.getBoundingClientRect().width + 20 : track.clientWidth; }
    function fitMore() {
      track.querySelectorAll('.rv-gcard').forEach(function (c) {
        if (c.classList.contains('is-open')) return;
        var q = c.querySelector('blockquote');
        c.querySelector('.rv-more').hidden = q.scrollHeight <= q.clientHeight + 1;
      });
    }
    function update() {
      fitMore();
      var max = track.scrollWidth - track.clientWidth;
      controls.hidden = max < 4;
      prev.disabled = track.scrollLeft < 4;
      next.disabled = track.scrollLeft > max - 4;
    }
    prev.addEventListener('click', function () { track.scrollBy({ left: -step(), behavior: reduceMotion ? 'auto' : 'smooth' }); });
    next.addEventListener('click', function () { track.scrollBy({ left: step(), behavior: reduceMotion ? 'auto' : 'smooth' }); });
    track.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(update);
    update();
  }

  // Layered carousel: the active review sits in the middle, its neighbors
  // tucked behind on each side. Rotates slowly; pauses on hover, focus, or
  // an opened review. Swipe or use the arrows/dots to move by hand.
  var INTERVAL = 6000;
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function wire(root) {
    var stage = root.querySelector('.rv-track');
    var cards = Array.prototype.slice.call(stage.children);
    var n = cards.length;
    var controls = root.querySelector('.rv-controls');
    var prev = root.querySelector('.rv-prev');
    var next = root.querySelector('.rv-next');
    var dots = root.querySelector('.rv-dots');
    var active = 0, timer = null, hover = false, focus = false;

    function offset(i) {
      var d = ((i - active) % n + n) % n;
      if (d > n / 2) d -= n;
      if (n === 2 && d !== 0) d = 1;
      return d;
    }
    function layout() {
      var h = 0;
      cards.forEach(function (c) { c.style.minHeight = ''; });
      cards.forEach(function (c, i) {
        var d = offset(i);
        c.setAttribute('data-pos', d === 0 ? 'center' : d === -1 ? 'left' : d === 1 ? 'right' : 'hidden');
        c.setAttribute('aria-hidden', d === 0 ? 'false' : 'true');
        c.inert = d !== 0;
        h = Math.max(h, c.offsetHeight);
      });
      cards.forEach(function (c) { c.style.minHeight = h + 'px'; });
      stage.style.height = h + 'px';
      for (var j = 0; j < dots.children.length; j++) dots.children[j].setAttribute('aria-current', j === active ? 'true' : 'false');
    }
    function go(i) { active = ((i % n) + n) % n; layout(); }
    function paused() { return hover || focus || root.querySelector('.rv-card.is-open'); }
    function start() {
      stop();
      if (n < 2 || reduceMotion) return;
      timer = setInterval(function () { if (!paused() && !document.hidden) go(active + 1); }, INTERVAL);
    }
    function stop() { if (timer) clearInterval(timer); timer = null; }

    controls.hidden = n < 2;
    for (var i = 0; i < n; i++) {
      var b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', 'Show review ' + (i + 1));
      b.addEventListener('click', (function (k) { return function () { go(k); start(); }; })(i));
      dots.appendChild(b);
    }
    prev.addEventListener('click', function () { go(active - 1); start(); });
    next.addEventListener('click', function () { go(active + 1); start(); });
    // Tapping a side card brings it to the middle.
    cards.forEach(function (c, i) {
      c.addEventListener('click', function () { if (offset(i) !== 0) { go(i); start(); } });
    });
    root.addEventListener('mouseenter', function () { hover = true; });
    root.addEventListener('mouseleave', function () { hover = false; });
    root.addEventListener('focusin', function () { focus = true; });
    root.addEventListener('focusout', function () { focus = false; });

    var x0 = null;
    stage.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    stage.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0;
      x0 = null;
      if (Math.abs(dx) > 40) { go(active + (dx < 0 ? 1 : -1)); start(); }
    }, { passive: true });

    root.rvLayout = layout;
    window.addEventListener('resize', layout);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(layout);
    layout();
    stage.classList.add('is-ready');
    start();
  }

  // Profile card (home page): review count plus Open/Closed from the Business Profile hours.
  var DEFAULT_PERIODS = [0, 1, 2, 3, 4, 5, 6].map(function (d) {
    return { open: { day: d, hour: 7, minute: 0 }, close: { day: d, hour: 21, minute: 0 } };
  });
  function fmtTime(h, m) {
    var ap = h >= 12 ? 'PM' : 'AM', hh = h % 12 || 12;
    return hh + (m ? ':' + (m < 10 ? '0' : '') + m : '') + '\u00a0' + ap;
  }
  function gbpCard(card, data) {
    var count = card.querySelector('.gbp-count');
    if (count && data && data.count) count.textContent = '(' + data.count + ')';
    var openEl = card.querySelector('.gbp-open'), nextEl = card.querySelector('.gbp-next');
    if (!openEl || !window.Intl) return;
    var periods = (data && data.periods && data.periods.length) ? data.periods : DEFAULT_PERIODS;
    try {
      // Current day and minute in Kansas time.
      var parts = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Chicago', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' }).formatToParts(new Date());
      var map = {};
      parts.forEach(function (x) { map[x.type] = x.value; });
      var day = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(map.weekday);
      var now = day * 1440 + (+map.hour % 24) * 60 + (+map.minute);
      var WEEK = 7 * 1440, best = null, current = null;
      periods.forEach(function (p) {
        if (!p.open || !p.close) return;
        var o = p.open.day * 1440 + p.open.hour * 60 + (p.open.minute || 0);
        var c = p.close.day * 1440 + p.close.hour * 60 + (p.close.minute || 0);
        if (c <= o) c += WEEK;
        if ((now >= o && now < c) || (now + WEEK >= o && now + WEEK < c)) current = p;
        var wait = (o - now + WEEK) % WEEK;
        if (!best || wait < best.wait) best = { wait: wait, p: p };
      });
      if (current) {
        openEl.textContent = 'Open';
        openEl.classList.remove('is-closed');
        if (nextEl) nextEl.textContent = ' \u00b7 Closes ' + fmtTime(current.close.hour, current.close.minute || 0);
      } else {
        openEl.textContent = 'Closed';
        openEl.classList.add('is-closed');
        if (nextEl) {
          if (best) {
            var o = best.p.open, sameDay = o.day === day;
            var label = sameDay ? '' : ' ' + ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'][o.day];
            nextEl.textContent = ' \u00b7 Opens ' + fmtTime(o.hour, o.minute || 0) + label;
          } else nextEl.textContent = '';
        }
      }
    } catch (e) {}
  }

  function render(root, data) {
    var score = root.querySelector('.rv-score');
    var based = root.querySelector('.rv-based');
    var viewport = root.querySelector('.rv-viewport');
    var reviewsUrl = safeUrl(data && data.reviewsUrl) || WRITE_URL;
    var writeUrl = safeUrl(data && data.writeReviewUrl) || WRITE_URL;
    var badge = root.querySelector('.rv-badge');
    if (badge) badge.href = reviewsUrl;

    if (data && data.rating && score) {
      score.querySelector('.rv-num').textContent = data.rating.toFixed(1);
      score.querySelector('.rv-stars-slot').innerHTML = stars(Math.round(data.rating));
      score.hidden = false;
      if (based) {
        based.innerHTML = 'Based on <a href="' + esc(reviewsUrl) + '" target="_blank" rel="noopener">' +
          data.count + ' Google review' + (data.count === 1 ? '' : 's') + '</a>';
        based.hidden = false;
      }
    }

    var gbp = root.querySelector('.gbp');
    if (gbp) gbpCard(gbp, data);

    var list = (data && data.reviews) || [];
    var track = viewport.querySelector('.rv-track');
    // Pages ship with the featured reviews already in the HTML (tools/seo/static_reviews.py).
    // Keep those if the live list can't load.
    var hasStatic = !!track.querySelector('.rv-gcard, .rv-card');
    if (!list.length && !hasStatic) {
      viewport.outerHTML = '<p class="rv-empty">Had a great experience? <a href="' + esc(writeUrl) + '" target="_blank" rel="noopener">Leave us a Google review</a>.</p>';
      return;
    }
    var rowMode = root.classList.contains('rv--cards');
    var grid = rowMode || root.classList.contains('rv--grid');
    if (list.length) track.innerHTML = list.map(rowMode ? rowCard : grid ? gridCard : card).join('');
    viewport.querySelectorAll('.rv-more').forEach(function (b) {
      b.addEventListener('click', function () {
        var open = b.getAttribute('aria-expanded') !== 'true';
        b.closest('.rv-card, .rv-gcard').classList.toggle('is-open', open);
        b.setAttribute('aria-expanded', open ? 'true' : 'false');
        b.textContent = open ? 'Show less' : 'Read more';
        if (root.rvLayout) root.rvLayout();
      });
    });
    if (grid) wireGrid(root); else wire(root);
  }

  fetch(ENDPOINT)
    .then(function (r) { return r.ok ? r.json() : null; })
    .catch(function () { return null; })
    .then(function (data) { blocks.forEach(function (b) { render(b, data); }); });
})();
