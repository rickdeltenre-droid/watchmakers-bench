# Watchmaker's Bench desktop app

This folder wraps the web game (`../index.html`) in an Electron desktop app for Windows. The web version is untouched: `scripts/prepare.js` copies `index.html` into `game/` at build time, bundles the Google Fonts so the app works offline, and adds `desktop-saves.js` and `desktop-ui.js`.

- **Saves:** the game still uses `localStorage`; `desktop-saves.js` mirrors every change to `saves.json` (plus `saves.json.bak`) in the app's data folder (`%APPDATA%\Watchmaker's Bench` on Windows) and restores from it on start-up.
- **Window:** starts full screen; F11, Alt+Enter or the game's own Full screen button toggles it, and Escape leaves it unless a game overlay is using Escape. The choice is remembered in `settings.json`.
- **Quit button:** `desktop-ui.js` adds a Quit button to the top menu in the desktop app only.
- **Icon:** `build/icon.svg`, exported to `build/icon.png` (512×512).

## Building

```
cd desktop
npm ci
npm start          # run it locally
npm run dist:win   # Windows installer + zip in dist/ (run on Windows)
```

GitHub Actions (`.github/workflows/desktop.yml`) builds the Windows installer and zip on every change and keeps them as a workflow artifact. When the version in `package.json` is new, it also publishes them as a GitHub release tagged `desktop-vX.Y.Z`; bump the version to publish a new release.
