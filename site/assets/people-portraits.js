/* DLS portrait enhancement. No frameworks, trackers or external image service. */
(() => {
  'use strict';
  const entries = Array.isArray(window.DLS_PEOPLE) ? window.DLS_PEOPLE : [];
  const normalize = value => String(value || '').normalize('NFC').trim();
  const data = new Map(entries.map(entry => [normalize(entry.name), entry]));
  // Portrait paths are relative to the site root (the folder above assets/), so they also work on /tr/.
  const base = document.currentScript && document.currentScript.src ? new URL('..', document.currentScript.src).href : document.baseURI;
  const safeUrl = value => {
    if (typeof value !== 'string' || !value.trim()) return null;
    try {
      const resolved = new URL(value, base);
      return ['http:', 'https:', 'file:'].includes(resolved.protocol) ? resolved.href : null;
    } catch (_) { return null; }
  };
  document.querySelectorAll('#community .person').forEach(person => {
    const entry = data.get(normalize(person.querySelector('.name')?.textContent));
    if (!entry) return;
    // Preserve the existing link, even when a different value is supplied.
    const profileUrl = safeUrl(entry.profileUrl);
    if (profileUrl && !person.querySelector('.people-link')) {
      const link = document.createElement('a');
      link.className = 'people-link';
      link.href = profileUrl;
      link.textContent = new URL(profileUrl).hostname.endsWith('linkedin.com')
        ? 'LinkedIn ↗' : 'Profile ↗';
      person.appendChild(link);
    }
    const portraitUrl = safeUrl(entry.portrait);
    if (!portraitUrl || person.classList.contains('has-portrait')) return;
    const info = document.createElement('div');
    info.className = 'person-info';
    while (person.firstChild) info.appendChild(person.firstChild);
    const figure = document.createElement('figure');
    figure.className = 'person-portrait';
    // The adjacent person's name supplies identity; avoid repeating it to AT.
    const img = document.createElement('img');
    img.alt = '';
    img.width = 400;
    img.height = 500;
    img.loading = 'lazy';
    img.decoding = 'async';
    if (typeof entry.objectPosition === 'string' &&
        /^(?:\d{1,3}(?:\.\d+)?%|center|top|bottom|left|right)(?:\s+(?:\d{1,3}(?:\.\d+)?%|center|top|bottom|left|right))?$/.test(entry.objectPosition)) {
      figure.style.setProperty('--portrait-position', entry.objectPosition);
    }
    figure.appendChild(img);
    person.append(figure, info);
    person.classList.add('has-portrait');
    img.addEventListener('error', () => {
      // A missing photo must never hide the person's information or links.
      figure.remove();
      while (info.firstChild) person.insertBefore(info.firstChild, info);
      info.remove();
      person.classList.remove('has-portrait');
    }, { once: true });
    img.src = portraitUrl;
  });
})();
