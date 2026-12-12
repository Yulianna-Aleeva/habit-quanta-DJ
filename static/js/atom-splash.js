export function initAtomSplash(delayMs = 1200) {
  const splash = document.getElementById('atom-splash');
  if (!splash) {
    return;
  }
  window.setTimeout(() => {
    splash.classList.add('atom-splash--hidden');
  }, delayMs);
}
