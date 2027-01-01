// What people use, counted with GoatCounter: no cookies, and each thing once per visit to the page.
(() => {
  const done = new Set(), waiting = [];
  const count = name => {
    if (done.has(name)) return; done.add(name);
    const send = window.goatcounter && window.goatcounter.count;
    if (send) send({ path: name, title: name, event: true }); else waiting.push(name);
  };
  document.getElementById('goat').addEventListener('load', () => waiting.splice(0).forEach(n => { done.delete(n); count(n); }));

  let timer = 0; // a step counts after a second on it, and only while it is on the screen
  document.addEventListener('step', e => { clearTimeout(timer); if (e.detail) timer = setTimeout(() => {
    if (document.getElementById('reel').getBoundingClientRect().bottom > innerHeight / 2) count('step-' + e.detail);
  }, 1000); });

  document.addEventListener('click', e => {
    const b = e.target.closest('a,button'); if (!b) return;
    const film = b.closest('.film'), slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
    if (b.id === 'next' && b.closest('.first')) count('open-steps');
    else if (b.dataset.clip) count('clip-' + b.dataset.clip.split('/').pop().replace('.mp4', ''));
    else if (b.dataset.watch) count('picture-' + slug(film.querySelector('h3').textContent));
    else if (b.hostname === 'youtu.be') count('youtube-' + slug((film || document.querySelector('[data-watch][aria-pressed=true]').closest('.film')).querySelector('h3').textContent));
    else if ('copy' in b.dataset) count('copy-' + (b.closest('.first') ? 'first-prompt' : b.closest('.ways > div').querySelector('ol') ? 'install-app' : 'install-claude-code'));
    else if (b.hash === '#install') count('go-to-install');
    else if (b.hostname === 'github.com') count('github');
  });
})();
