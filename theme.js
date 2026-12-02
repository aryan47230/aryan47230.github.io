(() => {
  const root = document.documentElement;
  try { root.dataset.theme = localStorage.getItem('aryan-theme') === 'dark' ? 'dark' : 'light'; } catch {}
  document.addEventListener('DOMContentLoaded', () => {
    const button = document.querySelector('.theme');
    const sync = () => {
      const dark = root.dataset.theme === 'dark';
      button.setAttribute('aria-pressed', String(dark));
    };
    sync();
    button.hidden = false;
    button.addEventListener('click', () => {
      root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem('aryan-theme', root.dataset.theme); } catch {}
      sync();
    });
  });
})();
