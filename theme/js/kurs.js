/* BIM Basic: Prüfregeln, Abschnittsleiste, Punkte auf- und zuklappen, Vortragsmodus, Quiz, Druckansichten. */
(function () {
  'use strict';
  var wurzel = document.documentElement;
  var folien = [].slice.call(document.querySelectorAll('.folie'));
  var punkte = [].slice.call(document.querySelectorAll('details.punkt'));
  var leiste = document.querySelector('.vortragsleiste');
  var stand = leiste && leiste.querySelector('.vl-stand');
  var alleKnopf = document.querySelector('[data-alle-punkte]');
  var modus = false, vollbild = false, f = 0, k = -1, merkOffen = [];


  /* ---------- Lernziele als Prüfregeln: Haken bleiben im Browser gespeichert ---------- */
  var regeln = document.querySelector('[data-pruefregeln]');
  if (regeln) {
    var schluessel = 'bim-basic:' + regeln.getAttribute('data-pruefregeln');
    var kaesten = [].slice.call(regeln.querySelectorAll('input[type=checkbox]'));
    var anzeige = regeln.querySelector('[data-pruef-stand]');
    var gespeichert = [];
    try { gespeichert = JSON.parse(localStorage.getItem(schluessel) || '[]'); } catch (fehler) { gespeichert = []; }
    var melde = function () {
      var erfuellt = kaesten.filter(function (c) { return c.checked; }).length;
      anzeige.textContent = erfuellt + ' von ' + kaesten.length + ' erfüllt';
      regeln.classList.toggle('alle', erfuellt === kaesten.length);
    };
    kaesten.forEach(function (c, i) {
      c.checked = gespeichert[i] === 1;
      c.addEventListener('change', function () {
        try { localStorage.setItem(schluessel, JSON.stringify(kaesten.map(function (x) { return x.checked ? 1 : 0; }))); } catch (fehler) { /* Speicher nicht verfügbar */ }
        melde();
      });
    });
    melde();
  }

  /* ---------- Leiste: aktuellen Abschnitt markieren ---------- */
  var marken = [].slice.call(document.querySelectorAll('.sprungmarken a'));
  if (marken.length && 'IntersectionObserver' in window) {
    var nachId = {};
    marken.forEach(function (a) { nachId[a.getAttribute('href').slice(1)] = a; });
    var beobachter = new IntersectionObserver(function (eintraege) {
      eintraege.forEach(function (e) {
        if (!e.isIntersecting) return;
        var ziel = nachId[e.target.id];
        if (!ziel) return;
        marken.forEach(function (a) { a.classList.toggle('aktiv', a === ziel); });
      });
    }, { rootMargin: '-15% 0px -70% 0px' });
    Object.keys(nachId).forEach(function (id) { var el = document.getElementById(id); if (el) beobachter.observe(el); });
  }

  /* ---------- Lesen: Punkte auf- und zuklappen ---------- */
  function allePunkte(offen, mitLoesung) {
    punkte.forEach(function (p) {
      if (offen && !mitLoesung && p.classList.contains('loesung')) return;
      p.open = offen;
    });
    if (alleKnopf) {
      alleKnopf.setAttribute('aria-pressed', offen ? 'true' : 'false');
      alleKnopf.textContent = offen ? 'Alle Punkte zuklappen' : 'Alle Punkte aufklappen';
    }
  }
  if (alleKnopf) {
    alleKnopf.addEventListener('click', function () {
      allePunkte(alleKnopf.getAttribute('aria-pressed') !== 'true', false);
    });
  }
  if (document.body.hasAttribute('data-punkte-offen')) allePunkte(true, false);

  /* ---------- Quiz ---------- */
  document.addEventListener('click', function (e) {
    var knopf = e.target.closest && e.target.closest('.antwort');
    if (!knopf) return;
    var frage = knopf.closest('.frage');
    [].forEach.call(frage.querySelectorAll('.antwort'), function (a) {
      a.classList.remove('gewaehlt', 'richtig', 'falsch');
      a.setAttribute('aria-pressed', 'false');
    });
    var richtig = knopf.getAttribute('data-richtig') === '1';
    knopf.classList.add('gewaehlt', richtig ? 'richtig' : 'falsch');
    knopf.setAttribute('aria-pressed', 'true');
    var text = (richtig ? 'Richtig. ' : 'Nicht richtig. ') + (knopf.getAttribute('data-rueck') || '');
    frage.querySelector('.rueckmeldung').textContent = text.trim();
  });

  /* ---------- Vortragsmodus ---------- */
  function schritte(folie) {
    return [].slice.call(folie.querySelectorAll('.schritt'));
  }
  function zeige() {
    folien.forEach(function (el, i) { el.classList.toggle('aktiv', i === f); });
    var folie = folien[f], s = schritte(folie), offen = null, einzeln = null;
    s.forEach(function (el, i) {
      if (i > k) return;
      if (el.tagName === 'DETAILS') offen = el;
      if (el.classList.contains('einzeln')) einzeln = el;
    });
    s.forEach(function (el, i) {
      el.classList.toggle('noch-nicht', i > k);
      if (el.tagName === 'DETAILS') el.open = el === offen;
      if (el.classList.contains('einzeln')) el.classList.toggle('vorbei', i <= k && el !== einzeln);
    });
    var ziel = k >= 0 ? s[k] : null;
    if (ziel && ziel.closest('details')) ziel = ziel.closest('details');
    if (ziel && ziel.scrollIntoView && !(ziel instanceof SVGElement)) ziel.scrollIntoView({ block: 'nearest' });
    else folie.scrollTop = 0;
    if (stand) {
      stand.textContent = 'Folie ' + (f + 1) + ' von ' + folien.length +
        (s.length ? ' · Schritt ' + (k + 1) + ' von ' + s.length : '');
    }
  }
  function weiter() {
    if (k < schritte(folien[f]).length - 1) k++;
    else if (f < folien.length - 1) { f++; k = -1; }
    zeige();
  }
  function zurueck() {
    if (k > -1) k--;
    else if (f > 0) { f--; k = schritte(folien[f]).length - 1; }
    zeige();
  }
  function start() {
    if (modus || !folien.length) return;
    modus = true;
    merkOffen = punkte.map(function (p) { return p.open; });
    f = 0;
    for (var i = 0; i < folien.length; i++) {
      if (folien[i].getBoundingClientRect().bottom > 120) { f = i; break; }
    }
    k = -1;
    wurzel.classList.add('vortrag');
    if (leiste) leiste.hidden = false;
    window.scrollTo(0, 0);
    zeige();
    try {
      var anfrage = wurzel.requestFullscreen && wurzel.requestFullscreen();
      if (anfrage && anfrage.then) anfrage.then(function () { vollbild = true; }, function () {});
    } catch (fehler) { /* Vollbild ist nicht verfügbar, der Vortrag läuft im Fenster. */ }
  }
  function ende() {
    if (!modus) return;
    modus = false;
    wurzel.classList.remove('vortrag');
    if (leiste) leiste.hidden = true;
    folien.forEach(function (el) {
      el.classList.remove('aktiv');
      schritte(el).forEach(function (s) { s.classList.remove('noch-nicht', 'vorbei'); });
    });
    punkte.forEach(function (p, i) { p.open = merkOffen[i]; });
    if (vollbild && document.fullscreenElement && document.exitFullscreen) document.exitFullscreen();
    vollbild = false;
    if (folien[f] && folien[f].scrollIntoView) folien[f].scrollIntoView({ block: 'start' });
  }
  document.addEventListener('fullscreenchange', function () {
    if (modus && vollbild && !document.fullscreenElement) ende();
  });
  document.addEventListener('click', function (e) {
    var z = e.target.closest ? e.target : null;
    if (!z) return;
    if (z.closest('[data-vortrag-start]')) return start();
    if (z.closest('[data-vortrag-weiter]')) return weiter();
    if (z.closest('[data-vortrag-zurueck]')) return zurueck();
    if (z.closest('[data-vortrag-ende]')) return ende();
    var kopf = z.closest('summary');
    if (modus && kopf && kopf.parentNode.classList.contains('schritt')) {
      e.preventDefault();
      var punkt = kopf.parentNode, war = punkt.open;
      schritte(folien[f]).forEach(function (s) { if (s.tagName === 'DETAILS') s.open = false; });
      punkt.open = !war;
    }
  });
  document.addEventListener('keydown', function (e) {
    if (!modus || e.altKey || e.ctrlKey || e.metaKey) return;
    var bedien = e.target.closest && e.target.closest('button, a, summary, input, textarea, select');
    var taste = e.key;
    if (taste === 'Escape') { ende(); }
    else if (taste === 'ArrowRight' || taste === 'PageDown' || ((taste === ' ' || taste === 'Enter') && !bedien)) { weiter(); }
    else if (taste === 'ArrowLeft' || taste === 'PageUp' || (taste === 'Backspace' && !bedien)) { zurueck(); }
    else if (taste === 'Home') { f = 0; k = -1; zeige(); }
    else return;
    e.preventDefault();
  });
  if (location.hash === '#vortrag') start();

  /* ---------- Druckansichten ---------- */
  var druck = /[?&]druck=(\w+)/.exec(location.search);
  function antwortblatt() {
    var uebung = document.querySelector('.abschnitt.uebung');
    if (!uebung || uebung.querySelector('.antwortblatt')) return;
    var tabelle = uebung.querySelector('.uebung-rumpf > table');
    if (!tabelle) return;
    var blatt = document.createElement('div');
    blatt.className = 'antwortblatt';
    [].forEach.call(tabelle.querySelectorAll('tbody tr'), function (zeile) {
      var titel = document.createElement('h3');
      titel.textContent = 'Antwort ' + zeile.cells[0].textContent.trim();
      blatt.appendChild(titel);
      for (var i = 0; i < 4; i++) {
        var linie = document.createElement('div');
        linie.className = 'zeile';
        blatt.appendChild(linie);
      }
    });
    tabelle.parentNode.insertBefore(blatt, tabelle.nextSibling);
    var kopf = document.createElement('div');
    kopf.className = 'blatt-kopfzeile';
    var titelSeite = document.getElementById('seitentitel');
    kopf.innerHTML = '<span></span><span>Name: ______________________ &nbsp; Datum: ____________</span>';
    kopf.firstChild.textContent = 'BIM Basic · ' + (titelSeite ? titelSeite.textContent : '');
    uebung.parentNode.insertBefore(kopf, uebung);
  }
  if (druck && druck[1] === 'uebung') {
    document.body.classList.add('druck-uebung');
    allePunkte(true, false);
    antwortblatt();
  } else if (druck && druck[1] === 'mitschrift') {
    // PDF zum Mitschreiben: alle Punkte offen, Notizspalte rechts (werkzeug/mitschrift.py)
    document.body.classList.add('druck-mitschrift');
    allePunkte(true, false);
  } else if (druck) {
    allePunkte(true, true);
  }
  var vorDruck = null;
  window.addEventListener('beforeprint', function () {
    if (druck) return;
    vorDruck = punkte.map(function (p) { return p.open; });
    punkte.forEach(function (p) { p.open = true; });
  });
  window.addEventListener('afterprint', function () {
    if (!vorDruck) return;
    punkte.forEach(function (p, i) { p.open = vorDruck[i]; });
    vorDruck = null;
  });

  /* Kursform: Kurzform oder Langform, gemerkt im Browser */
  (function () {
    if (document.documentElement.hasAttribute('data-kursform-fest')) return;
    var schluessel = 'bim-basic:kursform';
    function setze(form) {
      if (form) document.documentElement.setAttribute('data-kursform', form);
      else document.documentElement.removeAttribute('data-kursform');
      [].forEach.call(document.querySelectorAll('[data-kursform-wahl]'), function (b) {
        b.setAttribute('aria-pressed', String(b.getAttribute('data-kursform-wahl') === form));
      });
    }
    var form = null;
    try { form = localStorage.getItem(schluessel); } catch (e) {}
    setze(form);
    [].forEach.call(document.querySelectorAll('[data-kursform-wahl]'), function (b) {
      b.addEventListener('click', function () {
        var neu = b.getAttribute('data-kursform-wahl');
        if (document.documentElement.getAttribute('data-kursform') === neu) neu = null;
        try { if (neu) localStorage.setItem(schluessel, neu); else localStorage.removeItem(schluessel); } catch (e) {}
        setze(neu);
      });
    });
  })();
})();
