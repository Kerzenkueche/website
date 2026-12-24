/* Anfrage: baut aus dem Formular eine WhatsApp-Nachricht oder E-Mail. Es wird nichts gespeichert oder übertragen. */
{
  const FELDER = {
    Taufe: ['Name des Kindes', 'Taufdatum'], Kommunion: ['Name des Kindes', 'Datum der Kommunion'], Konfirmation: ['Name', 'Datum der Konfirmation'],
    Hochzeit: ['Eure Vornamen', 'Hochzeitsdatum'], Trauer: ['Name', 'Lebensdaten'], Geburtstag: ['Name', 'Geburtstag oder Zahl'], Schulanfang: ['Name des Kindes', 'Datum der Einschulung'], Deko: ['Welche Kerze', 'Bis wann'], 'Mehrere Kerzen': ['Anlass und Stückzahl', 'Termin'], 'Etwas anderes': ['Name auf der Kerze', 'Datum']
  };
  for (const f of document.querySelectorAll('.anfrage')) {
    const el = f.elements, wa = f.querySelector('.a-wa'), mail = f.querySelector('.a-mail');
    const adresse = mail.href.split('?')[0], nummer = wa.href.split('?')[0];
    let anlass = f.dataset.anlass || '';
    const neu = () => {
      const [n, d] = FELDER[anlass] || ['Name auf der Kerze', 'Datum'];
      f.querySelector('.l-name').textContent = n; f.querySelector('.l-datum').textContent = d;
      for (const k of f.querySelectorAll('.wahl button')) k.setAttribute('aria-pressed', k.dataset.w === anlass);
      const name = el.name.value.trim(), zeilen = [['Anlass', anlass], [n, name], [d, el.datum.value.trim()], ['Wünsche', el.wunsch.value.trim()]].filter(z => !(z[0] === 'Anlass' && anlass === 'Mehrere Kerzen'));
      const text = 'Hallo Monika und Armin, ich interessiere mich für ' + (anlass === 'Deko' ? 'eure Deko-Kerzen' : anlass === 'Mehrere Kerzen' ? 'mehrere Kerzen (Sammelbestellung)' : 'eine personalisierte Kerze') + '.\n\n' + zeilen.map(z => z[0] + ': ' + z[1]).join('\n');
      wa.href = nummer + '?text=' + encodeURIComponent(text);
      mail.href = adresse + '?subject=' + encodeURIComponent('Anfrage personalisierte Kerze' + (anlass ? ': ' + anlass : '')) + '&body=' + encodeURIComponent(text.replace(/\n/g, '\r\n'));
    };
    f.addEventListener('click', e => { const k = e.target.closest('.wahl button'); if (k) { anlass = k.dataset.w; neu(); } });
    f.addEventListener('input', neu);
    f.addEventListener('submit', e => e.preventDefault());
    neu();
    // Solange das Formular im Bild ist, stört der schwebende Knopf nur
    const io = new IntersectionObserver(e => document.body.classList.toggle('anfrage-aktiv', e[0].isIntersecting), { rootMargin: '-10% 0px' });
    io.observe(f);
  }
  // Großansicht der Galerie: Knopf „So eine Kerze anfragen“ mit dem Namen der gezeigten Kerze
  const wa = document.querySelector('a[href^="https://wa.me/"]');
  if (wa) {
    const nummer = wa.href.split('?')[0], zeichen = wa.querySelector('svg');
    new MutationObserver((_, mo) => {
      const lb = document.querySelector('dialog.lightbox');
      if (!lb) return;
      mo.disconnect();
      const cap = lb.querySelector('figcaption'), a = document.createElement('a');
      a.className = 'knopf lb-anfrage'; a.target = '_blank'; a.rel = 'noopener';
      a.innerHTML = (zeichen ? zeichen.outerHTML : '') + '<span>So eine Kerze anfragen</span>';
      cap.after(a);
      const neu = () => {
        const titel = cap.textContent.split('  ·  ')[0].trim();
        a.href = nummer + '?text=' + encodeURIComponent('Hallo Monika und Armin, ich habe auf eurer Website die Kerze „' + titel + '“ gesehen und hätte gern eine ähnliche.\n\nAnlass: \nName: \nDatum: ');
      };
      new MutationObserver(neu).observe(cap, { childList: true, characterData: true, subtree: true });
      neu();
    }).observe(document.body, { childList: true });
  }
}

/* Filmischer Einstieg und Einblenden beim Scrollen */
{
  const ruhig = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const kopf = document.querySelector('.site-header');
  const kino = document.querySelector('.kino');
  if (kino && kopf) {
    document.body.classList.add('kopf-frei');
    const mass = () => document.documentElement.style.setProperty('--kopf', kopf.offsetHeight + 'px');
    mass(); addEventListener('resize', mass);
    const film = kino.querySelector('.b-film');
    if (!ruhig) {
      film.loop = true;
      film.src = innerWidth < 700 ? '/design/einstieg-klein.mp4' : '/design/einstieg.mp4';
      film.play().catch(() => {});
    }
    let wartet = false;
    const rollen = () => {
      wartet = false;
      const h = kino.offsetHeight;
      kopf.classList.toggle('fest', scrollY > 24);
      if (!ruhig && scrollY < h) kino.style.setProperty('--s', Math.min(1, scrollY / h).toFixed(3));
    };
    addEventListener('scroll', () => { if (!wartet) { wartet = true; requestAnimationFrame(rollen); } }, { passive: true });
    rollen();
  }
  if (!ruhig && 'IntersectionObserver' in window) {
    const gruppen = ['.fakten li', '.teil .kopf', '.teil h2', '.a-kachel', '.weg li', '.ablauf .knopf', '.licht .innen > *', '.streifen figure', '.wir .innen > *', '.region .innen > *', '.fragen details', '.moment', '.checklist li', '.contact .anfrage', '.contact h2'];
    const seher = new IntersectionObserver((e) => e.forEach((x) => { if (x.isIntersecting) { x.target.classList.add('da'); seher.unobserve(x.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    gruppen.forEach((g) => {
      const nachEltern = new Map();
      document.querySelectorAll(g).forEach((el) => {
        if (el.classList.contains('zeig') || el.closest('.zeig') || el.closest('.buehne, .hero--page, dialog')) return;
        const n = nachEltern.get(el.parentNode) || 0; nachEltern.set(el.parentNode, n + 1);
        el.style.setProperty('--v', Math.min(n, 5) * 0.09 + 's');
        el.classList.add('zeig'); seher.observe(el);
      });
    });
    setTimeout(() => document.querySelectorAll('.zeig:not(.da)').forEach((el) => { if (el.getBoundingClientRect().top < innerHeight) el.classList.add('da'); }), 1500);
  }
}
