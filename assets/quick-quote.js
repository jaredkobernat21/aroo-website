// Quick quote for inner pages (same request as the home hero bar).
// Markup: <div class="qq" data-qq data-source="Topeka page"> with .qq-step1, .qq-step2,
// .qq-done and .qq-err inside. Posts to the aroo-service-request function and notes which
// page the request came from. Also counts taps on "text us" links (no personal info).
(function () {
  var ENDPOINT = 'https://pgcospvlhorcvssafjoo.supabase.co/functions/v1/aroo-service-request';
  var TEXT_LINK = ' Or <a href="sms:+17856008801?&amp;body=DOG" data-sms="qq-error">text DOG to (785) 600-8801</a>.';

  var promo = '';
  try {
    var qp = new URLSearchParams(location.search);
    promo = (qp.get('promo') || qp.get('code') || qp.get('ref') || '').replace(/[^a-z0-9_-]/gi, '').slice(0, 30).toUpperCase();
  } catch (e) {}

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; });
  }

  Array.prototype.forEach.call(document.querySelectorAll('[data-qq]'), function (box) {
    var step1 = box.querySelector('.qq-step1');
    var step2 = box.querySelector('.qq-step2');
    var done = box.querySelector('.qq-done');
    var err = box.querySelector('.qq-err');
    var zip = box.querySelector('input[name="zip"]');
    var dogs = box.querySelector('input[name="dogs"]');
    var contact = box.querySelector('input[name="contact"]');
    var contactLabel = box.querySelector('.qq-contact-label');
    var submit = step2.querySelector('button[type="submit"]');
    var hp = box.querySelector('input[name="website"]');
    var source = box.getAttribute('data-source') || 'website';
    var started = Date.now();

    function say(msg, html) { err[html ? 'innerHTML' : 'textContent'] = msg || ''; }

    zip.addEventListener('input', function () { zip.value = zip.value.replace(/\D/g, '').slice(0, 5); say(''); });
    dogs.addEventListener('input', function () { dogs.value = dogs.value.replace(/\D/g, '').slice(0, 2); say(''); });

    step1.addEventListener('submit', function (ev) {
      ev.preventDefault();
      if (!/^\d{5}$/.test(zip.value)) { say('Please enter a 5-digit ZIP code.'); zip.focus(); return; }
      var n = parseInt(dogs.value, 10);
      if (!(n >= 1 && n <= 99)) { say('Please enter how many dogs.'); dogs.focus(); return; }
      say('');
      step1.hidden = true;
      step2.hidden = false;
      contact.focus();
    });

    step2.addEventListener('change', function (ev) {
      if (ev.target.name !== 'method') return;
      var email = ev.target.value === 'email';
      contact.value = '';
      contact.type = email ? 'email' : 'tel';
      contact.inputMode = email ? 'email' : 'tel';
      contact.autocomplete = email ? 'email' : 'tel';
      contact.maxLength = email ? 254 : 20;
      contact.placeholder = email ? 'Email address' : 'Phone number';
      contactLabel.textContent = email ? 'Email address' : 'Phone number';
      say('');
      contact.focus();
    });
    contact.addEventListener('input', function () { say(''); });

    step2.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var method = step2.querySelector('input[name="method"]:checked').value;
      var v = contact.value.trim();
      var body = {
        action: 'request',
        zip: zip.value,
        dogs: String(parseInt(dogs.value, 10)),
        promo_code: promo,
        notes: 'Sent from the ' + source + ' (aroodog.com' + location.pathname + ')',
        website: hp ? hp.value : '',
        elapsed_ms: Date.now() - started
      };
      if (method === 'phone') {
        var d = v.replace(/\D/g, '');
        if (d.length === 11 && d.charAt(0) === '1') d = d.slice(1);
        if (d.length !== 10) { say('Please enter a 10-digit phone number.'); contact.focus(); return; }
        body.phone = d;
      } else {
        if (!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(v)) { say('Please enter a valid email address.'); contact.focus(); return; }
        body.email = v;
      }
      say('');
      submit.disabled = true;
      submit.textContent = 'Sending…';
      fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
        .then(function (res) {
          return res.json().catch(function () { return {}; }).then(function (data) { return { ok: res.ok && data.ok, data: data }; });
        })
        .then(function (r) {
          if (r.ok) {
            step2.hidden = true;
            done.hidden = false;
            done.focus();
            return;
          }
          var f = (r.data && r.data.fields) || {};
          var first = f.zip || f.dogs || f.phone || f.email || f.contact;
          var msg = first || (r.data && r.data.error) || 'We couldn’t send your request. Please try again.';
          say(escapeHtml(msg) + (/text us/i.test(msg) ? '' : TEXT_LINK), true);
        })
        .catch(function () {
          say('We couldn’t send your request. Please check your connection and try again.' + TEXT_LINK, true);
        })
        .then(function () {
          submit.disabled = false;
          submit.textContent = 'Send';
        });
    });
  });

  // "Get a free quote" links on this page jump to the form and focus the ZIP box.
  var first = document.querySelector('[data-qq]');
  if (first) {
    document.addEventListener('click', function (ev) {
      var a = ev.target.closest && ev.target.closest('a[href="#quote"]');
      if (!a) return;
      ev.preventDefault();
      first.scrollIntoView({ behavior: 'smooth', block: 'center' });
      var z = first.querySelector('.qq-step1:not([hidden]) input[name="zip"]') || first.querySelector('.qq-step2:not([hidden]) input[name="contact"]');
      if (z) setTimeout(function () { z.focus({ preventScroll: true }); }, 450);
    });
  }

  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href^="sms:"]');
    if (!a || !navigator.sendBeacon) return;
    try {
      navigator.sendBeacon(ENDPOINT, JSON.stringify({ action: 'event', event: 'sms_click', placement: a.getAttribute('data-sms') || 'other' }));
    } catch (e) {}
  });
})();
