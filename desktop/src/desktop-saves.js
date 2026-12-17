// Desktop save bridge. Runs inside the game page before the game's scripts.
// The game keeps using localStorage as it does on the web; every change is
// also written to a saves file on disk, and that file is loaded back into
// localStorage at start-up, so progress lives in a real file.
(function () {
  const bridge = window.wbDesktop;
  if (!bridge) return;
  const store = window.localStorage;
  const proto = Object.getPrototypeOf(store);
  const setItem = proto.setItem, removeItem = proto.removeItem, clear = proto.clear;

  const fromFile = bridge.loadSaves();
  if (fromFile && Object.keys(fromFile).length) {
    clear.call(store);
    for (const [k, v] of Object.entries(fromFile)) setItem.call(store, k, String(v));
  } else if (store.length) {
    // First run with an existing browser-side save: copy it into the file.
    const all = {};
    for (let i = 0; i < store.length; i++) { const k = store.key(i); all[k] = store.getItem(k); }
    bridge.replaceAll(all);
  }

  proto.setItem = function (k, v) {
    setItem.call(this, k, v);
    if (this === store) bridge.set(String(k), String(v));
  };
  proto.removeItem = function (k) {
    removeItem.call(this, k);
    if (this === store) bridge.remove(String(k));
  };
  proto.clear = function () {
    clear.call(this);
    if (this === store) bridge.replaceAll({});
  };
})();
