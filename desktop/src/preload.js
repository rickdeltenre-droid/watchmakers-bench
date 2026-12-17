const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('wbDesktop', {
  loadSaves: () => ipcRenderer.sendSync('saves:load'),
  set: (key, value) => ipcRenderer.send('saves:set', key, value),
  remove: (key) => ipcRenderer.send('saves:remove', key),
  replaceAll: (data) => ipcRenderer.send('saves:replace', data),
});
