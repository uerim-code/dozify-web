/*
 * The three calculators on dozify.app: protein, fibre and water, and the
 * weekly injection calendar.
 *
 * Why the words are not in this file: every sentence the visitor reads is in
 * the page markup, so tools/build-i18n.py translates it with the rest of the
 * page. This script only fills numbers and dates into <output> elements and
 * shows or hides whole sentences. Numbers and dates are formatted with Intl in
 * the page's own language (<html lang>), so 1,2 and 25. November come out right
 * without a table of locales here.
 *
 * Nothing leaves the browser: no request, no storage, no analytics event. The
 * .ics file is built in memory and handed to the browser as a download.
 */
(function () {
  'use strict';

  var LANG = document.documentElement.lang || 'en';
  var $ = function (id) { return document.getElementById(id); };

  function fmt(n, digits, fixed) {
    try {
      return new Intl.NumberFormat(LANG, { maximumFractionDigits: digits, minimumFractionDigits: fixed ? digits : 0 }).format(n);
    } catch (e) { return String(Math.round(n * Math.pow(10, digits)) / Math.pow(10, digits)); }
  }
  function setOut(id, text) { var el = $(id); if (el) el.textContent = text; }
  function show(id, on) { var el = $(id); if (el) el.hidden = !on; }
  function checked(name) {
    var el = document.querySelector('input[name="' + name + '"]:checked');
    return el ? el.value : null;
  }
  function num(el) {
    var v = parseFloat(String(el.value).replace(',', '.'));
    return isFinite(v) ? v : NaN;
  }

  /* ── Protein ────────────────────────────────────────────────────────────
     grams a day = body weight in kg × the advisory's g/kg range.
     1.2–1.6 g/kg during active weight reduction; 1.2–1.7 g/kg with strength
     training (Mozaffarian et al., Obesity Pillars 2025). 0.8 g/kg is shown
     only as the general adult allowance, for comparison. */
  var LB_PER_KG = 2.20462;

  function protein() {
    var w = $('pc-weight');
    var unit = checked('pc-unit') || 'kg';
    var raw = num(w);
    var kg = unit === 'lb' ? raw / LB_PER_KG : raw;
    var ok = isFinite(kg) && kg >= 30 && kg <= 300;
    w.setAttribute('aria-invalid', ok ? 'false' : 'true');
    show('pc-error', !ok);
    show('pc-output', ok);
    if (!ok) return;
    var high = checked('pc-training') === 'yes' ? 1.7 : 1.6;
    setOut('pc-low', fmt(kg * 1.2, 0));
    setOut('pc-high', fmt(kg * high, 0));
    setOut('pc-factor-high', fmt(high, 1));
    setOut('pc-kg', fmt(kg, 1));
    setOut('pc-rda', fmt(kg * 0.8, 0));
    show('pc-lb-note', unit === 'lb');
    setOut('pc-lb', fmt(raw, 1));
    // The advisory warns that actual weight can overstate needs in obesity;
    // past 100 kg the gap is large enough to say so next to the number.
    show('pc-heavy-note', kg >= 100);
  }

  /* ── Fibre and water ────────────────────────────────────────────────────
     US Adequate Intakes (National Academies): fibre 38/25 g (19–50, men/
     women), 30/21 g (51+), or 14 g per 1,000 kcal; total water 3.7/2.7 L, of
     which drinks about 3.0/2.2 L. EFSA: total water 2.5/2.0 L. */
  var FIBRE = { male: { young: 38, older: 30 }, female: { young: 25, older: 21 } };
  var WATER = { male: { total: 3.7, drinks: 3.0, efsa: 2.5 }, female: { total: 2.7, drinks: 2.2, efsa: 2.0 } };

  function fibreWater() {
    var sex = checked('fw-sex') || 'female';
    var age = checked('fw-age') || 'young';
    var kcalEl = $('fw-kcal');
    var kcal = num(kcalEl);
    var hasKcal = String(kcalEl.value).trim() !== '';
    var kcalOk = !hasKcal || (kcal >= 800 && kcal <= 5000);
    kcalEl.setAttribute('aria-invalid', kcalOk ? 'false' : 'true');
    show('fw-error', !kcalOk);
    setOut('fw-fiber', fmt(FIBRE[sex][age], 0));
    show('fw-kcal-line', hasKcal && kcalOk);
    if (hasKcal && kcalOk) {
      setOut('fw-kcal-out', fmt(kcal, 0));
      setOut('fw-fiber-kcal', fmt(kcal / 1000 * 14, 0));
    }
    var w = WATER[sex];
    setOut('fw-water', fmt(w.total, 1, true));
    setOut('fw-drinks', fmt(w.drinks, 1, true));
    setOut('fw-glasses', fmt(Math.round(w.drinks / 0.25), 0));
    setOut('fw-efsa', fmt(w.efsa, 1, true));
  }

  /* ── Weekly injection calendar ──────────────────────────────────────────
     The first date is the chosen weekday on or after the start date; the next
     seven follow at seven-day steps. No dose, no amount, no rule about missed
     or moved doses: those are in the leaflet and with the prescriber. */
  function isoDate(d) {
    return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  }
  function parseISO(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || '');
    if (!m) return null;
    var d = new Date(+m[1], +m[2] - 1, +m[3]);
    return isNaN(d.getTime()) ? null : d;
  }
  function doseDates() {
    var start = parseISO($('dc-start').value);
    var day = parseInt(checked('dc-day'), 10);
    if (!start || isNaN(day)) return null;
    var first = new Date(start.getFullYear(), start.getMonth(), start.getDate() + ((day - start.getDay() + 7) % 7));
    var out = [];
    for (var i = 0; i < 8; i++) {
      out.push(new Date(first.getFullYear(), first.getMonth(), first.getDate() + 7 * i));
    }
    return out;
  }
  function longDate(d) {
    try {
      return new Intl.DateTimeFormat(LANG, { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' }).format(d);
    } catch (e) { return d.toDateString(); }
  }
  function calendar() {
    var dates = doseDates();
    var startEl = $('dc-start');
    startEl.setAttribute('aria-invalid', dates ? 'false' : 'true');
    show('dc-error', !dates);
    show('dc-output', !!dates);
    var list = $('dc-list');
    list.textContent = '';
    if (!dates) return;
    dates.forEach(function (d) {
      var li = document.createElement('li');
      var t = document.createElement('time');
      t.dateTime = isoDate(d);
      t.textContent = longDate(d);
      li.appendChild(t);
      list.appendChild(li);
    });
  }

  // RFC 5545: escape text, fold lines at 75 octets (not characters: a
  // Japanese or Greek title is two or three bytes a character).
  function icsText(s) {
    return String(s).replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\r?\n/g, '\\n');
  }
  function fold(line) {
    var enc = new TextEncoder();
    if (enc.encode(line).length <= 75) return line;
    var out = [], cur = '', size = 0, limit = 75;
    for (var ch of line) {
      var b = enc.encode(ch).length;
      if (size + b > limit) { out.push(cur); cur = ' '; size = 1; limit = 75; }
      cur += ch; size += b;
    }
    out.push(cur);
    return out.join('\r\n');
  }
  function stamp(d) {
    return d.getUTCFullYear() + String(d.getUTCMonth() + 1).padStart(2, '0') + String(d.getUTCDate()).padStart(2, '0') +
      'T' + String(d.getUTCHours()).padStart(2, '0') + String(d.getUTCMinutes()).padStart(2, '0') + String(d.getUTCSeconds()).padStart(2, '0') + 'Z';
  }
  function compact(d) { return isoDate(d).replace(/-/g, ''); }

  function downloadIcs() {
    var dates = doseDates();
    if (!dates) { calendar(); $('dc-start').focus(); return; }
    var title = ($('dc-title').value || '').trim() || $('dc-default-title').textContent.trim();
    var note = $('dc-note').textContent.replace(/\s+/g, ' ').trim();
    var time = /^(\d{2}):(\d{2})$/.exec($('dc-time').value || '');
    var now = stamp(new Date());
    var rand = Math.random().toString(36).slice(2, 10);
    var lines = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Dozify//Injection calendar//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH'];
    dates.forEach(function (d, i) {
      lines.push('BEGIN:VEVENT');
      lines.push('UID:' + compact(d) + '-' + i + '-' + rand + '@dozify.app');
      lines.push('DTSTAMP:' + now);
      if (time) {
        // Floating local time: the reminder follows the phone's time zone,
        // which is what someone who travels with a weekly pen expects.
        lines.push('DTSTART:' + compact(d) + 'T' + time[1] + time[2] + '00');
        lines.push('DURATION:PT15M');
      } else {
        var next = new Date(d.getFullYear(), d.getMonth(), d.getDate() + 1);
        lines.push('DTSTART;VALUE=DATE:' + compact(d));
        lines.push('DTEND;VALUE=DATE:' + compact(next));
      }
      lines.push('SUMMARY:' + icsText(title));
      lines.push('DESCRIPTION:' + icsText(note));
      lines.push('TRANSP:TRANSPARENT');
      if (time) {
        lines.push('BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + icsText(title), 'TRIGGER:PT0M', 'END:VALARM');
      }
      lines.push('END:VEVENT');
    });
    lines.push('END:VCALENDAR');
    var body = lines.map(fold).join('\r\n') + '\r\n';
    var blob = new Blob([body], { type: 'text/calendar;charset=utf-8' });
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url;
    a.download = 'injection-calendar.ics';
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(url); a.remove(); }, 1000);
    show('dc-done', true);
  }

  function wire(formId, fn) {
    var form = $(formId);
    if (!form) return false;
    form.addEventListener('input', fn);
    form.addEventListener('change', fn);
    form.addEventListener('submit', function (e) { e.preventDefault(); fn(); });
    form.removeAttribute('data-nojs');
    var ns = form.parentNode.querySelector('.calc-noscript');
    if (ns) ns.hidden = true;
    fn();
    return true;
  }

  wire('protein-calc', protein);
  wire('fiber-water-calc', fibreWater);
  if ($('dose-calendar')) {
    var s = $('dc-start');
    if (!s.value) s.value = isoDate(new Date());
    wire('dose-calendar', calendar);
    $('dc-download').addEventListener('click', downloadIcs);
  }
})();
