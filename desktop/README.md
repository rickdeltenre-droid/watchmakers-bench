# Watchmaker's Bench desktop app

This folder wraps the web game (`../index.html`) in an Electron desktop app for Windows. The web version is untouched: `scripts/prepare.js` copies `index.html` into `game/` at build time, bundles the Google Fonts so the app works offline, and adds `desktop-saves.js`.

- **Saves:** the game still uses `localStorage`; `desktop-saves.js` mirrors every change to `saves.json` (plus `saves.json.bak`) in the app's data folder (`%APPDATA%\Watchmaker's Bench` on Windows) and restores from it on start-up.
- **Window:** starts full screen; F11 or Alt+Enter toggles, and the choice is remembered in `settings.json`.
- **Icon:** `build/icon.svg`, exported to `build/icon.png` (512×512).

## Building

```
cd desktop
npm ci
npm start          # run it locally
npm run dist:win   # Windows installer + zip in dist/ (run on Windows)
```

GitHub Actions (`.github/workflows/desktop.yml`) builds the Windows installer and zip on every change and keeps them as a workflow artifact. When the version in `package.json` is new, it also publishes them as a GitHub release tagged `desktop-vX.Y.Z`; bump the version to publish a new release.
