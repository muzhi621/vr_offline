/* Offline API shim for GitHub Pages: map POST APIs to static JSON fixtures */
(function () {
  var BASE = '/vr_offline';
  var MAP = {
  "/config/app": "_api/config_app.json",
  "/api/main/album/info": "_api/album_info.json",
  "/api/main/baidu/token": "_api/baidu_token.json"
};
  function resolve(url) {
    var u = String(url || '');
    try { u = new URL(u, location.href).pathname; } catch (e) {}
    if (u.indexOf(BASE + '/') === 0) u = u.slice(BASE.length);
    return MAP[u] || null;
  }
  var origOpen = XMLHttpRequest.prototype.open;
  XMLHttpRequest.prototype.open = function (method, url) {
    var m = String(method || 'GET').toUpperCase();
    var target = (m === 'POST') ? resolve(url) : null;
    if (target) {
      arguments[0] = 'GET';
      arguments[1] = BASE + '/' + target;
    }
    return origOpen.apply(this, arguments);
  };
  var origFetch = window.fetch;
  if (origFetch) {
    window.fetch = function (input, init) {
      var method = ((init && init.method) || (input && input.method) || 'GET').toUpperCase();
      var url = typeof input === 'string' ? input : (input && input.url);
      var target = (method === 'POST') ? resolve(url) : null;
      if (target) {
        var next = Object.assign({}, init || {}, { method: 'GET', body: undefined });
        return origFetch.call(this, BASE + '/' + target, next);
      }
      return origFetch.apply(this, arguments);
    };
  }
})();
