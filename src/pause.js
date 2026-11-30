// Pause control for the page's own SVG loops (WCAG 2.2.2). One delegated listener, so it also
// works on the copies the pinned-chapters moment makes of each step's visual.
const PLAY = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 3.5v9l7.5-4.5z"/></svg>';
const PAUSE = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 3h2.5v10H4.5zM9 3h2.5v10H9z"/></svg>';
const it = document.documentElement.lang.startsWith('it');
const L = it ? { pause: 'Metti in pausa l’animazione', play: 'Riprendi l’animazione' }
             : { pause: 'Pause the animation', play: 'Play the animation' };
function set(btn, paused) {
  btn.setAttribute('aria-pressed', paused ? 'true' : 'false');
  btn.setAttribute('aria-label', paused ? L.play : L.pause);
  btn.innerHTML = paused ? PLAY : PAUSE;
}
document.querySelectorAll('button.loop-pause[data-own]').forEach((b) => set(b, false));
document.addEventListener('click', (e) => {
  const btn = e.target.closest('button.loop-pause[data-own]');
  if (!btn) return;
  const box = btn.closest('.viz');
  if (!box) return;
  const paused = !box.classList.contains('is-paused');
  box.classList.toggle('is-paused', paused);
  set(btn, paused);
});
