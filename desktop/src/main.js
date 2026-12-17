const { app, BrowserWindow, Menu, ipcMain, shell } = require('electron');
const fs = require('fs');
const path = require('path');

app.setName("Watchmaker's Bench");

if (!app.requestSingleInstanceLock()) {
  app.quit();
}

const dataDir = () => app.getPath('userData');
const savesFile = () => path.join(dataDir(), 'saves.json');
const settingsFile = () => path.join(dataDir(), 'settings.json');

function readJson(file, fallback) {
  try { return JSON.parse(fs.readFileSync(file, 'utf8')); } catch { return fallback; }
}

// Write to a temp file, then rename, so a crash never leaves half a save.
function writeJson(file, data) {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  const tmp = file + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify(data, null, 2));
  fs.renameSync(tmp, file);
}

let saves = null;
function loadSaves() {
  if (saves) return saves;
  saves = readJson(savesFile(), null);
  if (!saves || typeof saves !== 'object') saves = readJson(savesFile() + '.bak', {});
  return saves;
}
function persistSaves() {
  const file = savesFile();
  if (fs.existsSync(file)) {
    try { fs.copyFileSync(file, file + '.bak'); } catch {}
  }
  writeJson(file, saves);
}

ipcMain.on('saves:load', (e) => { e.returnValue = loadSaves(); });
ipcMain.on('saves:set', (_e, key, value) => { loadSaves()[key] = value; persistSaves(); });
ipcMain.on('saves:remove', (_e, key) => { delete loadSaves()[key]; persistSaves(); });
ipcMain.on('saves:replace', (_e, data) => { saves = { ...data }; persistSaves(); });

let win = null;

ipcMain.on('win:is-fullscreen', (e) => { e.returnValue = !!win && win.isFullScreen(); });
ipcMain.on('win:set-fullscreen', (_e, on) => { if (win) win.setFullScreen(!!on); });
ipcMain.on('win:toggle-fullscreen', () => { if (win) win.setFullScreen(!win.isFullScreen()); });
// Saves are written as they happen, and this message arrives after them, so quitting is safe.
ipcMain.on('app:quit', () => app.quit());

const devIcon = path.join(__dirname, '..', 'build', 'icon.png');

function createWindow() {
  const settings = readJson(settingsFile(), { fullscreen: true });

  win = new BrowserWindow({
    title: "Watchmaker's Bench",
    // Packaged Windows builds use the icon embedded in the .exe; this covers `npm start`.
    ...(fs.existsSync(devIcon) ? { icon: devIcon } : {}),
    width: 1400,
    height: 900,
    minWidth: 800,
    minHeight: 600,
    backgroundColor: '#121619',
    fullscreen: settings.fullscreen !== false,
    autoHideMenuBar: true,
    show: false,
    webPreferences: {
      preload: path.join(__dirname, 'preload.js'),
      contextIsolation: true,
      sandbox: true,
      nodeIntegration: false,
      spellcheck: false,
    },
  });

  win.once('ready-to-show', () => win.show());

  // Keep the window title fixed instead of following the page.
  win.on('page-title-updated', (e) => e.preventDefault());

  const saveFullscreen = () => {
    writeJson(settingsFile(), { fullscreen: win.isFullScreen() });
    win.webContents.send('win:fullscreen-changed', win.isFullScreen());
  };
  win.on('enter-full-screen', saveFullscreen);
  win.on('leave-full-screen', saveFullscreen);

  // F11 or Alt+Enter toggles full screen.
  win.webContents.on('before-input-event', (e, input) => {
    if (input.type !== 'keyDown') return;
    if (input.key === 'F11' || (input.alt && input.key === 'Enter')) {
      e.preventDefault();
      win.setFullScreen(!win.isFullScreen());
    }
  });

  // Web links open in the normal browser, never inside the game window.
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (/^https?:/.test(url)) shell.openExternal(url);
    return { action: 'deny' };
  });
  win.webContents.on('will-navigate', (e, url) => {
    if (!url.startsWith('file:')) {
      e.preventDefault();
      if (/^https?:/.test(url)) shell.openExternal(url);
    }
  });

  win.loadFile(path.join(__dirname, '..', 'game', 'index.html'));
}

app.on('second-instance', () => {
  if (win) { if (win.isMinimized()) win.restore(); win.focus(); }
});

app.whenReady().then(() => {
  Menu.setApplicationMenu(null);
  createWindow();
});

app.on('window-all-closed', () => app.quit());
