// Copies the web game (../index.html) into game/ for the desktop app,
// bundles its Google Fonts so the app works offline, and adds the
// desktop save bridge. The web version (../index.html) is never changed.
const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '..');
const src = path.join(root, '..', 'index.html');
const out = path.join(root, 'game');
const fontsDir = path.join(out, 'fonts');
const FONT_LINK = /<link href="https:\/\/fonts\.googleapis\.com\/css2\?([^"]+)" rel="stylesheet">/;
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36';

async function bundleFonts(query) {
  const cssUrl = 'https://fonts.googleapis.com/css2?' + query.replace(/&amp;/g, '&');
  const res = await fetch(cssUrl, { headers: { 'User-Agent': UA } });
  if (!res.ok) throw new Error(`Font CSS download failed: ${res.status}`);
  let css = await res.text();
  const urls = [...new Set(css.match(/https:\/\/fonts\.gstatic\.com\/[^)]+/g) || [])];
  fs.mkdirSync(fontsDir, { recursive: true });
  for (const [i, url] of urls.entries()) {
    const name = `f${i}${path.extname(new URL(url).pathname) || '.woff2'}`;
    const r = await fetch(url);
    if (!r.ok) throw new Error(`Font download failed: ${url}`);
    fs.writeFileSync(path.join(fontsDir, name), Buffer.from(await r.arrayBuffer()));
    css = css.split(url).join(name);
  }
  fs.writeFileSync(path.join(fontsDir, 'fonts.css'), css);
  console.log(`Bundled ${urls.length} font files.`);
}

(async () => {
  fs.rmSync(out, { recursive: true, force: true });
  fs.mkdirSync(out, { recursive: true });
  let html = fs.readFileSync(src, 'utf8');

  const m = html.match(FONT_LINK);
  if (m) {
    await bundleFonts(m[1]);
    html = html
      .replace(/<link rel="preconnect" href="https:\/\/fonts\.g[^"]+"( crossorigin)?>\n?/g, '')
      .replace(FONT_LINK, '<link href="fonts/fonts.css" rel="stylesheet">');
  } else {
    console.warn('Google Fonts link not found; fonts will not be bundled.');
  }

  // The save bridge must run before the game's own scripts read localStorage.
  html = html.replace('<head>', '<head>\n<script src="desktop-saves.js"></script>\n<script src="desktop-ui.js"></script>');
  for (const f of ['desktop-saves.js', 'desktop-ui.js']) {
    fs.copyFileSync(path.join(root, 'src', f), path.join(out, f));
  }
  fs.writeFileSync(path.join(out, 'index.html'), html);
  console.log('Game copied to desktop/game/.');
})().catch((e) => { console.error(e); process.exit(1); });
