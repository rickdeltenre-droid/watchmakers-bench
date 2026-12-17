// Desktop-only additions to the game's interface. Runs in the game page.
// - Adds a Quit button to the top menu.
// - Makes the game's "Full screen" button control the app window.
// - Escape leaves full screen, unless it is closing something in the game.
(function () {
  const app = window.wbDesktop;
  if (!app) return;

  // Overlays that the game itself closes with Escape (or that need it).
  const OVERLAYS = '.reel, .vwr, .w3d, #ask.on, #radial:not([hidden])';
  let overlayWasOpen = false;
  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') overlayWasOpen = !!document.querySelector(OVERLAYS);
  }, true);

  document.addEventListener('DOMContentLoaded', () => {
    const fb = document.getElementById('fsH');
    const sync = (on) => {
      if (!fb) return;
      fb.textContent = on ? 'Exit full screen' : 'Full screen';
      fb.setAttribute('aria-pressed', String(on));
    };
    if (fb) {
      fb.onclick = () => app.toggleFullscreen();
      sync(app.isFullscreen());
      // The game updates this label from the browser's own full-screen state, which
      // the app doesn't use; keep it in step with the window instead.
      document.addEventListener('fullscreenchange', () => sync(app.isFullscreen()));
    }
    app.onFullscreenChange(sync);

    const nav = fb ? fb.parentElement : document.querySelector('header nav');
    if (nav) {
      const quit = document.createElement('button');
      quit.id = 'quitH';
      quit.type = 'button';
      quit.textContent = 'Quit';
      quit.title = 'Save and close the game (Alt+F4)';
      quit.onclick = () => app.quit();
      nav.appendChild(quit);
    }

    // Registered after the game's own handlers, so they run first.
    window.addEventListener('keydown', (e) => {
      if (e.key !== 'Escape' || e.ctrlKey || e.altKey || e.metaKey) return;
      if (overlayWasOpen || document.querySelector(OVERLAYS)) return;
      if (app.isFullscreen()) app.setFullscreen(false);
    });
  });
})();
