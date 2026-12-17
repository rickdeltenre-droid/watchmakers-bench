const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('wbDesktop', {
  loadSaves: () => ipcRenderer.sendSync('saves:load'),
  set: (key, value) => ipcRenderer.send('saves:set', key, value),
  remove: (key) => ipcRenderer.send('saves:remove', key),
  replaceAll: (data) => ipcRenderer.send('saves:replace', data),

  isFullscreen: () => ipcRenderer.sendSync('win:is-fullscreen'),
  setFullscreen: (on) => ipcRenderer.send('win:set-fullscreen', !!on),
  toggleFullscreen: () => ipcRenderer.send('win:toggle-fullscreen'),
  onFullscreenChange: (fn) => ipcRenderer.on('win:fullscreen-changed', (_e, on) => fn(on)),
  quit: () => ipcRenderer.send('app:quit'),
});
