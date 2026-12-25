// Light and dark switch
document.querySelectorAll('.theme').forEach(b => b.addEventListener('click', () => {
  const root = document.documentElement;
  const dark = root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
  root.dataset.theme = dark ? 'light' : 'dark';
  try { localStorage.setItem('theme', root.dataset.theme); } catch {}
}));
// Copy a paper's BibTeX
document.querySelectorAll('[data-bib]').forEach(b => b.addEventListener('click', async () => {
  const label = b.querySelector('span');
  try { await navigator.clipboard.writeText(b.dataset.bib); label.textContent = 'BibTeX copied'; }
  catch { label.textContent = 'Copy failed'; }
  setTimeout(() => { label.textContent = 'Cite'; }, 1800);
}));
